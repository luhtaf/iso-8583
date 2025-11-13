"""
ISO 8583 Simulator - Main Application
GUI application to send ISO 8583 messages
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
from iso8583_parser import ISO8583Message
from iso8583_sender import ISO8583Sender

class ISO8583SimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ISO 8583 Simulator")
        self.root.geometry("900x700")
        
        self.sender = None
        self.create_widgets()
        
    def create_widgets(self):
        # Connection Frame
        conn_frame = ttk.LabelFrame(self.root, text="Connection Settings", padding="10")
        conn_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=5)
        
        ttk.Label(conn_frame, text="Host:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.host_entry = ttk.Entry(conn_frame, width=30)
        self.host_entry.insert(0, "localhost")
        self.host_entry.grid(row=0, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(conn_frame, text="Port:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.port_entry = ttk.Entry(conn_frame, width=10)
        self.port_entry.insert(0, "8583")
        self.port_entry.grid(row=0, column=3, sticky=tk.W, padx=5)
        
        ttk.Label(conn_frame, text="Timeout (s):").grid(row=0, column=4, sticky=tk.W, padx=5)
        self.timeout_entry = ttk.Entry(conn_frame, width=10)
        self.timeout_entry.insert(0, "30")
        self.timeout_entry.grid(row=0, column=5, sticky=tk.W, padx=5)
        
        self.length_header_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(conn_frame, text="Use Length Header", variable=self.length_header_var).grid(row=0, column=6, padx=10)
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="ISO 8583 Message Input", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=5)
        
        # Input Type Selection
        type_frame = ttk.Frame(input_frame)
        type_frame.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        ttk.Label(type_frame, text="Input Type:").pack(side=tk.LEFT, padx=5)
        self.input_type = tk.StringVar(value="raw")
        ttk.Radiobutton(type_frame, text="Raw Message", variable=self.input_type, 
                       value="raw", command=self.toggle_input_type).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(type_frame, text="Fields (JSON)", variable=self.input_type, 
                       value="fields", command=self.toggle_input_type).pack(side=tk.LEFT, padx=5)
        
        # Raw Message Input
        self.raw_frame = ttk.Frame(input_frame)
        self.raw_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(self.raw_frame, text="Message:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.message_entry = scrolledtext.ScrolledText(self.raw_frame, width=100, height=5)
        self.message_entry.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        self.message_entry.insert('1.0', '0200B238000102C080000000000000001000161234567890123456000000100000')
        
        # Fields Input (initially hidden)
        self.fields_frame = ttk.Frame(input_frame)
        
        ttk.Label(self.fields_frame, text="MTI:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.mti_entry = ttk.Entry(self.fields_frame, width=10)
        self.mti_entry.insert(0, "0200")
        self.mti_entry.grid(row=0, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(self.fields_frame, text="Fields (JSON):").grid(row=1, column=0, sticky=(tk.N, tk.W), pady=5)
        self.fields_text = scrolledtext.ScrolledText(self.fields_frame, width=100, height=5)
        self.fields_text.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        sample_fields = {
            "2": "1234567890123456",
            "3": "000000",
            "4": "000000100000",
            "11": "123456",
            "41": "TERM0001",
            "42": "MERCHANT000001"
        }
        self.fields_text.insert('1.0', json.dumps(sample_fields, indent=2))
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Parse Message", command=self.parse_message).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Build Message", command=self.build_message).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Send Message", command=self.send_message).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_output).pack(side=tk.LEFT, padx=5)
        
        # Output Frame
        output_frame = ttk.LabelFrame(self.root, text="Output", padding="10")
        output_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=5)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, width=100, height=20)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=1)
        input_frame.columnconfigure(0, weight=1)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
    def toggle_input_type(self):
        """Toggle between raw and fields input"""
        if self.input_type.get() == "raw":
            self.fields_frame.grid_remove()
            self.raw_frame.grid()
        else:
            self.raw_frame.grid_remove()
            self.fields_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def parse_message(self):
        """Parse ISO 8583 message"""
        try:
            message = self.message_entry.get('1.0', tk.END).strip()
            if not message:
                messagebox.showwarning("Warning", "Please enter a message to parse")
                return
            
            iso_msg = ISO8583Message()
            if iso_msg.parse(message):
                self.output_text.insert(tk.END, f"\n{'='*60}\n")
                self.output_text.insert(tk.END, f"PARSED MESSAGE\n")
                self.output_text.insert(tk.END, f"{'='*60}\n")
                self.output_text.insert(tk.END, str(iso_msg))
                self.output_text.insert(tk.END, f"\nMessage Dict:\n{json.dumps(iso_msg.to_dict(), indent=2)}\n")
                self.output_text.see(tk.END)
            else:
                messagebox.showerror("Error", "Failed to parse message")
        except Exception as e:
            messagebox.showerror("Error", f"Parse error: {str(e)}")
    
    def build_message(self):
        """Build ISO 8583 message from fields"""
        try:
            mti = self.mti_entry.get().strip()
            fields_json = self.fields_text.get('1.0', tk.END).strip()
            
            if not mti or not fields_json:
                messagebox.showwarning("Warning", "Please enter MTI and fields")
                return
            
            fields_dict = json.loads(fields_json)
            # Convert string keys to integers
            fields = {int(k): v for k, v in fields_dict.items()}
            
            iso_msg = ISO8583Message()
            message = iso_msg.build(mti, fields)
            
            self.output_text.insert(tk.END, f"\n{'='*60}\n")
            self.output_text.insert(tk.END, f"BUILT MESSAGE\n")
            self.output_text.insert(tk.END, f"{'='*60}\n")
            self.output_text.insert(tk.END, f"Message: {message}\n")
            self.output_text.insert(tk.END, f"Length: {len(message)} characters\n")
            self.output_text.see(tk.END)
            
            # Update raw message entry
            self.message_entry.delete('1.0', tk.END)
            self.message_entry.insert('1.0', message)
            
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid JSON format in fields")
        except Exception as e:
            messagebox.showerror("Error", f"Build error: {str(e)}")
    
    def send_message(self):
        """Send ISO 8583 message"""
        try:
            # Get message
            if self.input_type.get() == "raw":
                message = self.message_entry.get('1.0', tk.END).strip()
            else:
                # Build message first
                mti = self.mti_entry.get().strip()
                fields_json = self.fields_text.get('1.0', tk.END).strip()
                fields_dict = json.loads(fields_json)
                fields = {int(k): v for k, v in fields_dict.items()}
                iso_msg = ISO8583Message()
                message = iso_msg.build(mti, fields)
            
            if not message:
                messagebox.showwarning("Warning", "No message to send")
                return
            
            # Get connection settings
            host = self.host_entry.get().strip()
            port = int(self.port_entry.get().strip())
            timeout = int(self.timeout_entry.get().strip())
            use_length_header = self.length_header_var.get()
            
            self.output_text.insert(tk.END, f"\n{'='*60}\n")
            self.output_text.insert(tk.END, f"SENDING MESSAGE\n")
            self.output_text.insert(tk.END, f"{'='*60}\n")
            self.output_text.insert(tk.END, f"Host: {host}:{port}\n")
            self.output_text.insert(tk.END, f"Timeout: {timeout}s\n")
            self.output_text.insert(tk.END, f"Length Header: {use_length_header}\n")
            self.output_text.insert(tk.END, f"Message: {message}\n\n")
            self.output_text.see(tk.END)
            self.root.update()
            
            # Send message
            sender = ISO8583Sender(host=host, port=port, timeout=timeout)
            response = sender.send_and_wait(message, use_length_header=use_length_header, auto_disconnect=True)
            
            if response:
                self.output_text.insert(tk.END, f"\nResponse received: {response}\n")
                
                # Try to parse response
                iso_resp = ISO8583Message()
                if iso_resp.parse(response):
                    self.output_text.insert(tk.END, f"\nParsed Response:\n{str(iso_resp)}\n")
            else:
                self.output_text.insert(tk.END, f"\nNo response received or connection failed\n")
            
            self.output_text.see(tk.END)
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid port or timeout value: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Send error: {str(e)}")
            self.output_text.insert(tk.END, f"\nError: {str(e)}\n")
            self.output_text.see(tk.END)
    
    def clear_output(self):
        """Clear output text"""
        self.output_text.delete('1.0', tk.END)

def main():
    root = tk.Tk()
    app = ISO8583SimulatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
