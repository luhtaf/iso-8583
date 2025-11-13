"""
ISO 8583 Message Parser and Builder
Handles parsing and building of ISO 8583 messages
"""

class ISO8583Message:
    def __init__(self):
        self.mti = ""
        self.bitmap = ""
        self.fields = {}
        
    def parse(self, message):
        """Parse ISO 8583 message"""
        try:
            # Extract MTI (Message Type Indicator) - first 4 characters
            self.mti = message[:4]
            remaining = message[4:]
            
            # Extract Primary Bitmap (16 hex characters = 64 bits)
            primary_bitmap = remaining[:16]
            remaining = remaining[16:]
            
            # Convert hex bitmap to binary
            bitmap_binary = bin(int(primary_bitmap, 16))[2:].zfill(64)
            
            # Check if secondary bitmap exists (bit 1 set)
            if bitmap_binary[0] == '1':
                secondary_bitmap = remaining[:16]
                remaining = remaining[16:]
                bitmap_binary += bin(int(secondary_bitmap, 16))[2:].zfill(64)
            
            self.bitmap = bitmap_binary
            
            # Parse fields based on bitmap
            field_formats = self._get_field_formats()
            
            for i, bit in enumerate(bitmap_binary[1:], start=2):  # Skip bit 1
                if bit == '1':
                    field_num = i
                    field_format = field_formats.get(field_num, {'type': 'LLVAR', 'length': 0})
                    
                    if field_format['type'] == 'FIXED':
                        field_length = field_format['length']
                        self.fields[field_num] = remaining[:field_length]
                        remaining = remaining[field_length:]
                    elif field_format['type'] == 'LLVAR':
                        length = int(remaining[:2])
                        self.fields[field_num] = remaining[2:2+length]
                        remaining = remaining[2+length:]
                    elif field_format['type'] == 'LLLVAR':
                        length = int(remaining[:3])
                        self.fields[field_num] = remaining[3:3+length]
                        remaining = remaining[3+length:]
            
            return True
        except Exception as e:
            print(f"Error parsing message: {e}")
            return False
    
    def build(self, mti, fields):
        """Build ISO 8583 message from MTI and fields"""
        self.mti = mti
        self.fields = fields
        
        # Determine which bits to set
        field_numbers = sorted(fields.keys())
        max_field = max(field_numbers) if field_numbers else 0
        
        # Determine if we need secondary bitmap
        need_secondary = max_field > 64
        bitmap_length = 128 if need_secondary else 64
        
        # Create bitmap
        bitmap_binary = ['0'] * bitmap_length
        if need_secondary:
            bitmap_binary[0] = '1'  # Set bit 1 for secondary bitmap
        
        for field_num in field_numbers:
            if field_num > 1:  # Skip field 1 (bitmap itself)
                bitmap_binary[field_num - 1] = '1'
        
        # Convert bitmap to hex
        bitmap_str = ''.join(bitmap_binary)
        primary_bitmap_hex = hex(int(bitmap_str[:64], 2))[2:].zfill(16).upper()
        
        secondary_bitmap_hex = ""
        if need_secondary:
            secondary_bitmap_hex = hex(int(bitmap_str[64:], 2))[2:].zfill(16).upper()
        
        # Build message
        message = self.mti + primary_bitmap_hex + secondary_bitmap_hex
        
        # Add fields
        field_formats = self._get_field_formats()
        for field_num in field_numbers:
            if field_num == 1:  # Skip bitmap field
                continue
                
            field_value = str(fields[field_num])
            field_format = field_formats.get(field_num, {'type': 'LLVAR', 'length': 0})
            
            if field_format['type'] == 'FIXED':
                # Pad or truncate to fixed length
                message += field_value.ljust(field_format['length'])[:field_format['length']]
            elif field_format['type'] == 'LLVAR':
                # Add length prefix (2 digits)
                message += str(len(field_value)).zfill(2) + field_value
            elif field_format['type'] == 'LLLVAR':
                # Add length prefix (3 digits)
                message += str(len(field_value)).zfill(3) + field_value
        
        return message
    
    def _get_field_formats(self):
        """Define ISO 8583 field formats (simplified)"""
        return {
            2: {'type': 'LLVAR', 'length': 19},    # Primary Account Number
            3: {'type': 'FIXED', 'length': 6},      # Processing Code
            4: {'type': 'FIXED', 'length': 12},     # Amount, Transaction
            7: {'type': 'FIXED', 'length': 10},     # Transmission Date & Time
            11: {'type': 'FIXED', 'length': 6},     # System Trace Audit Number
            12: {'type': 'FIXED', 'length': 6},     # Local Transaction Time
            13: {'type': 'FIXED', 'length': 4},     # Local Transaction Date
            18: {'type': 'FIXED', 'length': 4},     # Merchant Type
            22: {'type': 'FIXED', 'length': 3},     # POS Entry Mode
            25: {'type': 'FIXED', 'length': 2},     # POS Condition Code
            32: {'type': 'LLVAR', 'length': 11},    # Acquiring Institution ID
            35: {'type': 'LLVAR', 'length': 37},    # Track 2 Data
            37: {'type': 'FIXED', 'length': 12},    # Retrieval Reference Number
            38: {'type': 'FIXED', 'length': 6},     # Authorization ID Response
            39: {'type': 'FIXED', 'length': 2},     # Response Code
            41: {'type': 'FIXED', 'length': 8},     # Card Acceptor Terminal ID
            42: {'type': 'FIXED', 'length': 15},    # Card Acceptor ID Code
            43: {'type': 'FIXED', 'length': 40},    # Card Acceptor Name/Location
            48: {'type': 'LLLVAR', 'length': 999},  # Additional Data
            49: {'type': 'FIXED', 'length': 3},     # Currency Code, Transaction
            52: {'type': 'FIXED', 'length': 16},    # PIN Data
            53: {'type': 'FIXED', 'length': 16},    # Security Related Control Info
            55: {'type': 'LLLVAR', 'length': 999},  # ICC Data
            90: {'type': 'FIXED', 'length': 42},    # Original Data Elements
            102: {'type': 'LLVAR', 'length': 28},   # Account ID 1
            103: {'type': 'LLVAR', 'length': 28},   # Account ID 2
        }
    
    def get_field(self, field_num):
        """Get field value"""
        return self.fields.get(field_num, "")
    
    def set_field(self, field_num, value):
        """Set field value"""
        self.fields[field_num] = value
    
    def to_dict(self):
        """Convert message to dictionary"""
        return {
            'mti': self.mti,
            'bitmap': self.bitmap,
            'fields': self.fields
        }
    
    def __str__(self):
        """String representation"""
        result = f"MTI: {self.mti}\n"
        result += f"Bitmap: {self.bitmap}\n"
        result += "Fields:\n"
        for field_num, value in sorted(self.fields.items()):
            result += f"  Field {field_num}: {value}\n"
        return result
