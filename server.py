import os
import psutil
from mcp.server.fastmcp import FastMCP

# Create the MCP Server
mcp = FastMCP("System Monitor")

@mcp.tool()
def get_cpu_usage() -> str:
    """
    Get the current CPU usage across all cores.
    Returns the percentage of CPU utilized.
    """
    cpu_percent = psutil.cpu_percent(interval=1.0)
    per_cpu = psutil.cpu_percent(interval=None, percpu=True)
    return f"Total CPU Usage: {cpu_percent}%\\nPer-Core Usage: {per_cpu}"

@mcp.tool()
def get_memory_usage() -> str:
    """
    Get the current RAM and Swap memory usage of the system.
    Returns memory statistics in human-readable format.
    """
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    
    def bytes_to_gb(b):
        return round(b / (1024**3), 2)
        
    return (f"RAM - Total: {bytes_to_gb(mem.total)}GB, "
            f"Used: {bytes_to_gb(mem.used)}GB ({mem.percent}%), "
            f"Available: {bytes_to_gb(mem.available)}GB\\n"
            f"SWAP - Total: {bytes_to_gb(swap.total)}GB, "
            f"Used: {bytes_to_gb(swap.used)}GB ({swap.percent}%)")

@mcp.tool()
def get_disk_usage(path: str = "/") -> str:
    """
    Get disk space usage for a specific path (defaults to root '/').
    Returns total, used, and free space.
    """
    try:
        disk = psutil.disk_usage(path)
        
        def bytes_to_gb(b):
            return round(b / (1024**3), 2)
            
        return (f"Disk '{path}' - Total: {bytes_to_gb(disk.total)}GB, "
                f"Used: {bytes_to_gb(disk.used)}GB ({disk.percent}%), "
                f"Free: {bytes_to_gb(disk.free)}GB")
    except Exception as e:
        return f"Error reading disk path '{path}': {str(e)}"

@mcp.tool()
def get_top_processes(limit: int = 5) -> str:
    """
    Get the top memory-consuming processes currently running.
    Returns the PID, name, and memory percentage of the top processes.
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
            
    # Sort by memory percent
    processes.sort(key=lambda p: p.get('memory_percent', 0) or 0, reverse=True)
    
    result = "Top Processes by Memory Usage:\\n"
    for i, p in enumerate(processes[:limit]):
        mem = p.get('memory_percent', 0)
        mem_str = f"{mem:.2f}%" if mem is not None else "Unknown"
        result += f"{i+1}. PID: {p['pid']} | Name: {p['name']} | Mem: {mem_str}\\n"
        
    return result

if __name__ == "__main__":
    print("Starting MCP System Monitor Server...")
    mcp.run()
