import psutil
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP Server
mcp = FastMCP(
    "System Monitor", 
    description="An MCP Server for real-time system monitoring (CPU, RAM, Disk, Network)"
)

@mcp.tool()
def get_cpu_stats() -> str:
    """Get real-time CPU usage statistics including per-core loads."""
    cpu_percent = psutil.cpu_percent(interval=0.5)
    per_core = psutil.cpu_percent(interval=0.5, percpu=True)
    freq = psutil.cpu_freq()
    
    stats = f"Total CPU Usage: {cpu_percent}%\n"
    stats += f"Per-Core Usage: {', '.join(f'{core}%' for core in per_core)}\n"
    if freq:
        stats += f"Current Frequency: {freq.current:.2f}Mhz"
        
    return stats

@mcp.tool()
def get_memory_stats() -> str:
    """Get system RAM and Swap memory usage statistics."""
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    
    def format_bytes(bytes_val):
        return f"{bytes_val / (1024 ** 3):.2f} GB"
        
    stats = "=== RAM ===\n"
    stats += f"Total: {format_bytes(mem.total)}\n"
    stats += f"Used:  {format_bytes(mem.used)} ({mem.percent}%)\n"
    stats += f"Free:  {format_bytes(mem.available)}\n\n"
    
    stats += "=== SWAP ===\n"
    stats += f"Total: {format_bytes(swap.total)}\n"
    stats += f"Used:  {format_bytes(swap.used)} ({swap.percent}%)\n"
    stats += f"Free:  {format_bytes(swap.free)}"
    
    return stats

@mcp.tool()
def get_disk_stats() -> str:
    """Get disk usage statistics for all mounted partitions."""
    partitions = psutil.disk_partitions()
    stats = ""
    
    def format_bytes(bytes_val):
        return f"{bytes_val / (1024 ** 3):.2f} GB"
        
    for p in partitions:
        try:
            usage = psutil.disk_usage(p.mountpoint)
            stats += f"Drive {p.device} ({p.mountpoint}):\n"
            stats += f"  Total: {format_bytes(usage.total)}\n"
            stats += f"  Used:  {format_bytes(usage.used)} ({usage.percent}%)\n"
            stats += f"  Free:  {format_bytes(usage.free)}\n"
            stats += f"  Type:  {p.fstype}\n\n"
        except PermissionError:
            continue
            
    return stats.strip()

@mcp.tool()
def list_top_processes(limit: int = 10, sort_by: str = "cpu") -> str:
    """List top running processes sorted by 'cpu' or 'memory'."""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
            
    # Sort processes
    if sort_by.lower() == "memory":
        processes = sorted(processes, key=lambda p: p['memory_percent'] or 0, reverse=True)
    else:
        processes = sorted(processes, key=lambda p: p['cpu_percent'] or 0, reverse=True)
        
    stats = f"{'PID':<8} | {'NAME':<25} | {'CPU %':<8} | {'MEM %':<8}\n"
    stats += "-" * 55 + "\n"
    
    for p in processes[:limit]:
        cpu = f"{p['cpu_percent']:.1f}" if p['cpu_percent'] else "0.0"
        mem = f"{p['memory_percent']:.1f}" if p['memory_percent'] else "0.0"
        stats += f"{str(p['pid']):<8} | {str(p['name'])[:24]:<25} | {cpu:<8} | {mem:<8}\n"
        
    return stats

if __name__ == "__main__":
    mcp.run()
