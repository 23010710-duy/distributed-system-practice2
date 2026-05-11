from xmlrpc.server import SimpleXMLRPCServer

def student_info():
    return "23010710 - Le Anh Duy | 23010616 - Dinh Xuan Tai"

server = SimpleXMLRPCServer(("0.0.0.0", 8000))

server.register_function(student_info, "student_info")

print("RPC Server running...")

server.serve_forever()