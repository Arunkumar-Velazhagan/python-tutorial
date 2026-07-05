def decimal_to_hex(decimal):
    if decimal == 0:
        return "0"
    
    hex_digits = "0123456789ABCDEF"
    hex_value = ""
    
    while decimal > 0:
        remainder = decimal % 16
        hex_value = hex_digits[remainder] + hex_value
        decimal = decimal // 16
    
    return hex_value
num = 255
print("Hexadecimal:", decimal_to_hex(num))
