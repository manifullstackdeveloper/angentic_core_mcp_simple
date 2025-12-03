import sys
print(sys.path)

try:
    import mcp_server
    import mcp_server.components
    print("mcp_server FOUND")
except Exception as e:
    print("mcp_server NOT FOUND:", e)
