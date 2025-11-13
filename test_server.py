"""
Test Server for ISO 8583 Simulator
Simple echo server for testing the simulator
"""

import socket
import struct
import threading

class ISO8583TestServer:
    def __init__(self, host='localhost', port=8583):
        self.host = host
        self.port = port
        self.server_socket = None
        self.running = False
        
    def start(self):
        """Start the test server"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            self.running = True
            
            print(f"Test server started on {self.host}:{self.port}")
            print("Waiting for connections...")
            
            while self.running:
                try:
                    client_socket, address = self.server_socket.accept()
                    print(f"\nConnection from {address}")
                    
                    # Handle client in a separate thread
                    client_thread = threading.Thread(target=self.handle_client, args=(client_socket, address))
                    client_thread.daemon = True
                    client_thread.start()
                    
                except Exception as e:
                    if self.running:
                        print(f"Accept error: {e}")
                    
        except Exception as e:
            print(f"Server error: {e}")
        finally:
            if self.server_socket:
                self.server_socket.close()
    
    def handle_client(self, client_socket, address):
        """Handle client connection"""
        try:
            # Read length header (2 bytes)
            length_data = client_socket.recv(2)
            if not length_data:
                print(f"No data from {address}")
                return
            
            message_length = struct.unpack('!H', length_data)[0]
            print(f"Expecting message of {message_length} bytes")
            
            # Read message
            message_data = b''
            while len(message_data) < message_length:
                chunk = client_socket.recv(message_length - len(message_data))
                if not chunk:
                    break
                message_data += chunk
            
            message = message_data.decode('ascii')
            print(f"Received: {message}")
            
            # Parse MTI and create response
            if len(message) >= 4:
                mti = message[:4]
                
                # Change MTI to response (0200 -> 0210, 0400 -> 0410, etc.)
                if mti.startswith('0'):
                    response_mti = mti[:2] + '1' + mti[3]
                else:
                    response_mti = mti
                
                # Create simple response (MTI + bitmap + response code 00)
                # For simplicity, we'll echo back with modified MTI and add response code
                response = response_mti + message[4:]
                
                # If it's a financial transaction, insert approval code
                if response_mti in ['0210', '0410']:
                    # Add/modify field 39 (response code) to '00' (approved)
                    # For simplicity, just append it if not present
                    response += '00'
                
                print(f"Sending response: {response}")
                
                # Send response with length header
                response_bytes = response.encode('ascii')
                response_length = len(response_bytes)
                length_header = struct.pack('!H', response_length)
                
                client_socket.sendall(length_header + response_bytes)
                print(f"Response sent ({response_length} bytes)")
            
        except Exception as e:
            print(f"Client handling error: {e}")
        finally:
            client_socket.close()
            print(f"Connection closed: {address}")
    
    def stop(self):
        """Stop the server"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print("Server stopped")

def main():
    server = ISO8583TestServer(host='localhost', port=8583)
    
    try:
        server.start()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop()

if __name__ == "__main__":
    main()
