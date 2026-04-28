# 🖥️ System Monitor MCP Server

A powerful Model Context Protocol (MCP) server that empowers AI assistants (like Claude) with the ability to monitor your system's hardware metrics in real-time.

## ✨ Features
This server exposes the following tools to the AI:
- `get_cpu_stats`: Read real-time total and per-core CPU usage, and frequency.
- `get_memory_stats`: Read detailed RAM and Swap memory usage (Total, Used, Free).
- `get_disk_stats`: Read partition mounts and space usage for all connected drives.
- `list_top_processes`: List running processes sorted by CPU or Memory usage.

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/P1Piyush/mcp-sys-monitor.git
cd mcp-sys-monitor
```

2. Install the required Python packages:
```bash
pip install -r requirements.txt
```

## 🚀 Usage with Claude Desktop

To use this server with the Claude Desktop app, add the following configuration to your `claude_desktop_config.json`:

**On macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
**On Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "sys-monitor": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-sys-monitor/mcp_sys_monitor.py"]
    }
  }
}
```

Make sure to replace `/absolute/path/to/` with the actual path where you cloned this repository.

## 🛠 Tech Stack
- Python 3.10+
- [MCP SDK](https://github.com/modelcontextprotocol/python-sdk) (`mcp`)
- `psutil` for cross-platform system metrics extraction.

## 🤝 Contributing
Contributions are extremely welcome! Feel free to open an issue or pull request to add new metrics (e.g., GPU monitoring, Network I/O, etc.).

## 📄 License
MIT License
