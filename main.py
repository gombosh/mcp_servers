from fastmcp import FastMCP

app = FastMCP()

@app.tool("hello")
async def hello():
    """
    A simple hello command.
    """
    return "world"

if __name__ == "__main__":
    app.run()
