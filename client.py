import xmlrpc.client

proxy = xmlrpc.client.ServerProxy(
    "http://localhost:8000/"
)

result = proxy.student_info()

print(result)