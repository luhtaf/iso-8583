"""
ISO 8583 Message Sender
Handles sending ISO 8583 messages over TCP/IP
"""

import socket
import struct
import time

class ISO8583Sender:
    def __init__(self, host='localhost', port=8583, timeout=30):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.socket = None
        
    def connect(self):
        """Establish connection to the server"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(self.timeout)
            self.socket.connect((self.host, self.port))
            print(f"Connected to {self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"Connection error: {e}")
            return False
    
    def disconnect(self):
        """Close connection"""
        if self.socket:
            try:
                self.socket.close()
                print("Disconnected")
            except:
                pass
            self.socket = None
    
    def send_message(self, message, use_length_header=True):
        """
        Send ISO 8583 message
        
        Args:
            message: ISO 8583 message string
            use_length_header: If True, prepends 2-byte length header
        
        Returns:
            Response message or None
        """
        try:
            if not self.socket:
                if not self.connect():
                    return None
            
            # Convert message to bytes
            message_bytes = message.encode('ascii')
            
            # Add length header if required
            if use_length_header:
                length = len(message_bytes)
                length_header = struct.pack('!H', length)  # 2-byte big-endian
                full_message = length_header + message_bytes
            else:
                full_message = message_bytes
            
            # Send message
            print(f"\nSending message ({len(message_bytes)} bytes):")
            print(f"Message: {message}")
            self.socket.sendall(full_message)
            
            # Receive response
            if use_length_header:
                # Read 2-byte length header
                length_data = self._recv_exactly(2)
                if not length_data:
                    return None
                response_length = struct.unpack('!H', length_data)[0]
                
                # Read response
                response_bytes = self._recv_exactly(response_length)
            else:
                # Read until connection closes or timeout
                response_bytes = self.socket.recv(4096)
            
            if response_bytes:
                response = response_bytes.decode('ascii')
                print(f"\nReceived response ({len(response_bytes)} bytes):")
                print(f"Response: {response}")
                return response
            else:
                print("No response received")
                return None
                
        except socket.timeout:
            print("Timeout waiting for response")
            return None
        except Exception as e:
            print(f"Send error: {e}")
            return None
    
    def _recv_exactly(self, num_bytes):
        """Receive exactly num_bytes from socket"""
        data = b''
        while len(data) < num_bytes:
            chunk = self.socket.recv(num_bytes - len(data))
            if not chunk:
                return None
            data += chunk
        return data
    
    def send_and_wait(self, message, use_length_header=True, auto_disconnect=False):
        """
        Send message and wait for response, with automatic connection management
        
        Args:
            message: ISO 8583 message string
            use_length_header: If True, prepends 2-byte length header
            auto_disconnect: If True, disconnects after receiving response
        
        Returns:
            Response message or None
        """
        response = self.send_message(message, use_length_header)
        
        if auto_disconnect:
            self.disconnect()
        
        return response
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()
