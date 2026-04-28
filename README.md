# 🖥️ System Monitor MCP Server

A powerful Model Context Protocol (MCP) server that empowers AI assistants (like Claude) with the ability to monitor your system's hardware metrics in real-time. This server uses the standard Python `psutil` library.

## ✨ Features
This server exposes the following tools to the AI:
- **`get_cpu_usage`**: Returns total and per-core CPU utilization percentages.
- **`get_memory_usage`**: Returns human-readable RAM and Swap usage (Total, Used, Free).
- **`get_disk_usage`**: Returns storage metrics for any given path (defaults to `/`).
- **`get_top_processes`**: Returns a sorted list of the top memory-consuming processes and their PIDs.

## 📦 Installation

Ensure you have Python installed. Set up your virtual environment and install the required dependencies:

```bash
/usr/bin/python3 -m venv venv
source venv/bin/activate
pip install mcp psutil
```

## 🚀 Usage with Claude Desktop

To use this server with the Claude Desktop app, add the following configuration to your `claude_desktop_config.json`:

**On macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
**On Windows:** `%APPDATA%\\Claude\\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "sys-monitor": {
      "command": "/absolute/path/to/mcp-sys-monitor/venv/bin/python",
      "args": ["/absolute/path/to/mcp-sys-monitor/server.py"]
    }
  }
}
```

Make sure to replace `/absolute/path/to/` with the actual path where you cloned this repository.

## 🛠 Tech Stack
- Python 3.10+
- [MCP SDK](https://github.com/modelcontextprotocol/python-sdk) (`mcp` package)
- `psutil` for cross-platform system metrics extraction.
