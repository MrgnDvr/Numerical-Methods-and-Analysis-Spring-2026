#Assignment 2 - converting decimals to binary and binary to decimal 

#take input from user 
#interpret input format - following format: a.b x 10^(e)
#must also take in more standard format: 10.25

#The program then outputs the number in IEEE 754 single precision format like so: s e1e2e3e4e5e6e7e8 m1m2m3 ... m23

import struct
import math 
import re
from decimal import Decimal, getcontext, InvalidOperation
import re

#chat gpt smplfed solut1on

getcontext().prec = 50


def parse_input(user_input):
    s = user_input.strip().lower().replace(" ", "")

    # ax10^b format (more robust)
    sci_match = re.fullmatch(r'([+-]?\d*\.?\d+)x10\^([+-]?\d+)', s)

    if sci_match:
        a, b = sci_match.groups()
        return Decimal(a) * (Decimal(10) ** int(b))

    # Normal decimal or e-notation
    return Decimal(s)

def float_to_ieee754(num):
    packed = struct.pack('!f', num)   # pack as 32-bit float
    bits = ''.join(f'{byte:08b}' for byte in packed)
    return format_ieee32(bits)

def format_ieee32(bitstring):
    if len(bitstring) != 32:
        raise ValueError("Must be exactly 32 bits")

    sign = bitstring[0]
    exponent = bitstring[1:9]
    mantissa = bitstring[9:]

    return f"{sign} {exponent} {mantissa}"

def main():
    while True:
        print("Enter a number:")
        print("Examples:")
        print("  6.25")
        print("  1.25x10^3\n")

        user_input = input(">>> ")

        try:
            value = parse_input(user_input)
            print("\nParsed value:", value)
            print(float_to_ieee754(value))
        except InvalidOperation as e:
            print("\nDecimal parsing failed.")
            print("You entered:", user_input)
            print("Error:", e)
        except Exception as e:
            print("\nOther error:", e)

#fnd way to properly accept nput and splce together exponent and decmal 
#process results ///

'''
def main():
    print("Enter a decimal number: ")
    print("Examples: ")
    print(" 6.25")
    print(" 6.25 x 10^3")
    print()

    user_input = input(">>> ")

    try: 
        decimal_val = parse_input(user_input)
    except: 
        print("Invalid input format.")
        return
    
    print("\nParsed value: ")
    print(decimal_val)



def parse_input(user_input):
   user_input = user_input.lower.replace(" ", "")
   match = re.match(r"([0-9.]+)x10\^([-+]?\d+)", user_input)

   if match: 
       i, j = match.groups()
       return Decimal(i) * (Decimal(10) ** int(j))
   
   return Decimal(user_input)
   
                            


def manual_conversion_decimal_to_binary(decimal_num):
    #split process
    partial_num, whole_num = split_whole_and_partial_num(decimal_num)

    #whole_num conversion
    binary_whole_num = whole_num_binary_conversion(whole_num)

    #partial num conversion
    binary_partial_num = partial_num_binary_conversion(partial_num)

    #join and bias function??

    exponent, mantissa = normalize_binary(binary_whole_num, binary_partial_num)
    
    biased_exponent = bias_exponent(exponent)

    binary_exponent = exponent_to_binary(biased_exponent)

    binary_mantissa = mantissa[:23].ljust(23, '0')
    
    
    return binary_exponent, binary_mantissa


def whole_num_binary_conversion(whole_num):
    #finding binary is taking whole num and dividing by 2 and taking remainder until whole num is equal to 1 
    binary_whole_num =  ''

    while whole_num > 1:
        whole_num, remainder = divmod(whole_num, 2)
        binary_whole_num = str(remainder) + binary_whole_num

    binary_whole_num = str(whole_num) + binary_whole_num

    return binary_whole_num

#finalized partial num logic + new split logic 
def partial_num_binary_conversion(partial_num):
    #finding binary by taking partial_num and multiplying by 2 
    #if result > 1 -> store the 1 and then mult by 2 again 
    #if result < 1 -> multiply by 2 again 
    #continue till 23 bit count for mantissa

    binary_partial_num = ''
    temp_result = 0 
    counter = 0

    for i in range(23):
        if partial_num != 1:
            if partial_num*2 > 1:
                #append 1 to binary partial and then calculate next partial num
                binary_partial_num = binary_partial_num + '1'
                partial_num, temp_result = split_whole_and_partial_num(partial_num*2)
            
            if partial_num*2 < 1:
                #append 0 to binary partial and then calculate next partial num 
                binary_partial_num = binary_partial_num + '0'
                partial_num = partial_num * 2
            counter += 1   
    
        if counter >= 23:
            if partial_num*2 == 1:
                binary_partial_num = binary_partial_num + '1'
                break


    return binary_partial_num   


def split_whole_and_partial_num(decimal_num: str): #accepts strings strictly maintain precision when operating
    decimal_num = Decimal(decimal_num) #Decimal needs string for exaxct output
    whole_num = int(decimal_num)
    partial_num = decimal_num - whole_num

    return partial_num, whole_num

def normalize_binary(binary_whole_num, binary_partial_num):
    #full_joined_binary = whole_num + '.' + partial_num
    if binary_whole_num != '0':
        exponent = len(binary_whole_num) - 1
        mantissa = binary_whole_num[1:] + binary_partial_num
    else:
        first = binary_partial_num.find("1")
        exponent = -(first + 1)
        mantissa = binary_partial_num[first + 1:]
    
    return exponent, mantissa

def bias_exponent(exponent, bias=127):
    return exponent, bias

def exponent_to_binary(biased_exponent):
    return format(biased_exponent, '08b')
'''


if __name__ == "__main__":
    main()


