import argparse
from urllib.parse import urlparse
from zeromcp import McpServer

mcp = McpServer("binref")


@mcp.tool
def binref_cmd(command: str) -> str:
    """A simple command that echoes back the command received."""
    return f"Received command: {command}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MCP Example Server")
    parser.add_argument(
        "--transport",
        help="Transport (stdio or http://host:port)",
        default="http://127.0.0.1:5001",
    )
    args = parser.parse_args()
    if args.transport == "stdio":
        mcp.stdio()
    else:
        url = urlparse(args.transport)
        if url.hostname is None or url.port is None:
            raise Exception(f"Invalid transport URL: {args.transport}")

        mcp.serve(url.hostname, url.port)

        try:
            input("\nServer is running, press Enter or Ctrl+C to stop...")
        except (KeyboardInterrupt, EOFError):
            print("\n\nStopping server...")
            mcp.stop()
