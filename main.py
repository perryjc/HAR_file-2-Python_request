from wsgiref import headers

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
# will be true if the request has a body, otherwise false
def has_request_body(request_object):
    http_method = request_object["method"]
    if http_method in ["POST", "PUT", "PATCH"]:
        return True
    else:
        return False

def make_output_file(new_file, output_text):
    # creates and opens new file
    imagebytes = open(new_file, 'w')
    # writes the bytes to the new file
    imagebytes.write(output_text)
    # closes file
    imagebytes.close()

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

def parse_constants(request_object):
    http_method = request_object["method"]
    url = request_object["url"]
    parts = url.split("/", 3)
    root_site = "/".join(parts[:3])
    endpoint = "/" + parts[3] if len(parts) > 3 else "/"
    return http_method, root_site, endpoint

def parse_headers(request_object):
    headers = request_object["headers"]
    request_headers = {header["name"]: header["value"] for header in headers}
    return request_headers

def parse_body(request_object):
    request_body = request_object["postData"]["text"]
    return request_body

def final_output(http_method, root_site, endpoint, request_headers, request_body=None):
    output_text = f"http_method = {http_method}\n"
    output_text += f"url = {root_site}\n"
    output_text += f"endpoint = {endpoint}\n"
    output_text += "\n"
    output_text += "request_headers = {\n"
    for header, value in request_headers.items():
        output_text += f"{header}: {value}\n"
    if request_body:
        output_text += f"request_body =\n{request_body}\n"
    return output_text

# function exictuion 
request_object = har_cleanup(har_text)
http_method, root_site, endpoint = parse_constants(request_object)
request_headers = parse_headers(request_object)
if has_request_body(request_object):
    request_body = parse_body(request_object)
final_output_text = final_output(http_method, root_site, endpoint, request_headers, request_body if has_request_body(request_object) else None)
# FINAL CODE TO MAKE AND WRITE OUTPUT FILE
# output_text = parse_headers(har_text)
# uncomment to accually write new file
# make_output_file(new_file, output_text)

# DEBUG PRINTS (remove when done)
print(final_output_text)