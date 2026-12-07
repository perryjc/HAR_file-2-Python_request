import requests
import json
import sys

# Function to make output file name from the inputed file name
def har_2_txt(input_file):
    # see "file_id.py" for the line by line
    file = input_file
    # file.har -> file_parsed.txt
    file_new = file.replace(".har", "_parsed.txt")
    return file_new

# helper function to see if the request has a body
def has_request_body(request_object):
    http_method = request_object["method"]
    if http_method in ["POST", "PUT", "PATCH"]:
        return True
    else:
        return False

# Code Reused from Base64Decode.py
# allows the file to be called when lauching the script or as an input
try:
    file = sys.argv[1]
except IndexError:
    file = input("Enter name of the file you would like to parse (or hit `enter` to exit): ")
    # if input is empty or nothing, script ends early, otherwise it continues
    if(file == "" or not file):
        print("")
        print("File not found. Exiting script.")
        sys.exit()
    else:
        print("")
        print("Parsing file...")

# parses for original filename and ensures that input file is .txt
new_file = har_2_txt(file)
# reads inputed file and places it into a veriable
f = open(file)
har_text = f.read()

# Parseing fuction key:
# `har_cleanup` - removes unessassary data, like responce and other info
# `parse_constants` - parses Method, URL, timestamp, and endpoint
# `parse_headers` - parses headers and values, returns a dictionary 
# `parse_body` - Checks if the request has a body (like POST or PUT) and parses it, returns a dictionary
# `final_output` - combines all outputs into a single string to print

# har_cleanup function
def har_cleanup(har_text):
    har_dict = json.loads(har_text)
    request_object = har_dict["log"]["entries"][0]["request"]
    return request_object

# Main parse function 
def parse_headers(har_text):
    return "balls"

# function exictuion 
request_object = har_cleanup(har_text)

# will be true if the request has a body, otherwise false
request_body = has_request_body(request_object)

# FINAL CODE TO MAKE AND WRITE OUTPUT FILE
output_text = parse_headers(har_text)

# creates and opens new file
imagebytes = open(new_file, 'w')
# writes the bytes to the new file
imagebytes.write(output_text)
# closes file
imagebytes.close()