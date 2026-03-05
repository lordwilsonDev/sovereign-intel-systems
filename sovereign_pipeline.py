import asyncio
import os
import json
import time
import subprocess
import socket
import re
from typing import Dict, Any, List
from rich.console import Console

console = Console()

class SovereignPipeline:
    """
    Sovereign Meta-Cognitive Dashboard Engine.
    Executes Jack Roberts' 5-Phase autonomous pipeline to orchestrate
    deep research via NotebookLM MCP tools.
    """
    def __init__(self, topic: str):
        self.topic = topic
        self.notebook_id = None
        self.output_dir = f"Sovereign Intel - {self.topic.replace(' ', '_')}"
        
    async def run(self):
        console.print(f"[bold cyan]=== Initiating Sovereign Pipeline for: {self.topic} ===[/bold cyan]\n")
        
        await self._phase_0_pre_research()
        await self._phase_1_oracle_protocol()
        await self._phase_2_deep_research()
        await self._phase_3_artifact_generation()
        await self._phase_4_indexing()
        await self._phase_5_dashboard()
        await self._phase_6_deployment()
        
        console.print(f"\n[bold green]=== Sovereign Pipeline Completed ==="
                      f"\nLocal Dashboard: file://{os.path.abspath(self.output_dir)}/index.html[/bold green]")

    async def _mcp_dispatch(self, action: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Mock MCP Dispatcher.
        In a real deployment, this hooks into the MCP Transport layer (StdioServerTransport etc.)
        """
        console.print(f"[dim]Dispatching MCP Tool: {action}[/dim]")
        
        # Simulate processing delay
        await asyncio.sleep(1)
        
        # Mock responses based on action
        if action == "notebook_create":
            return {"status": "success", "notebook_id": f"nb_{int(time.time())}"}
        elif action == "research_start":
            return {"status": "completed", "task_id": f"task_{int(time.time())}", "sources_found": 53}
        elif action == "notebook_query" or action == "studio_create":
            return {"status": "success", "content": f"Simulated artifact content for {self.topic}"}
            
        return {"status": "success"}

    async def _phase_0_pre_research(self):
        console.print("[bold magenta]Phase 0: Recursive Inversion & Pre-Research[/bold magenta]")
        console.print("  [>] Analyzing input via MoIE logic...")
        await asyncio.sleep(1.5)
        console.print("  [>] Identifying hidden anomalies and counter-intuitive truths...")
        self.seed_data = f"Inverted synthesis data for {self.topic}."
        console.print("  [+] Sovereign Seed Data synthesized.\n")

    async def _phase_1_oracle_protocol(self):
        console.print("[bold magenta]Phase 1: The Oracle Protocol (Notebook Ingestion)[/bold magenta]")
        
        # Create Notebook
        res = await self._mcp_dispatch("notebook_create", {"title": f"Sovereign Intel: {self.topic}"})
        self.notebook_id = res.get("notebook_id")
        console.print(f"  [+] Created NotebookLM instance [{self.notebook_id}]")
        
        # Inject Seed Data
        await self._mcp_dispatch("source_add", {
            "notebook_id": self.notebook_id,
            "source_type": "text",
            "title": f"{self.topic} - Sovereign Seed & Inversion Anomalies",
            "text": self.seed_data,
            "wait": True
        })
        console.print("  [+] Injected Sovereign Seed Data\n")

    async def _phase_2_deep_research(self):
        console.print("[bold magenta]Phase 2: Autonomous Deep Research[/bold magenta]")
        
        res = await self._mcp_dispatch("research_start", {
            "notebook_id": self.notebook_id,
            "query": f"{self.topic} AND internal anomalies deep systemic analysis",
            "source": "web",
            "mode": "deep"
        })
        sources_found = res.get("sources_found", 0)
        task_id = res.get("task_id", "task_001")
        console.print(f"  [+] Deep research completed. Discovered {sources_found} sources.")
        
        # Batch Import
        batch_size = 20
        for i in range(0, sources_found, batch_size):
            chunk = list(range(i, min(i + batch_size, sources_found)))
            console.print(f"  [>] Importing sources chunk: {chunk[0]}-{chunk[-1]}")
            await self._mcp_dispatch("research_import", {
                "notebook_id": self.notebook_id,
                "task_id": task_id,
                "source_indices": chunk
            })
            await asyncio.sleep(0.5) # Simulate Notebook processing delay
        console.print("  [+] All sources synced to Oracle Engine.\n")

    async def _phase_3_artifact_generation(self):
        console.print("[bold magenta]Phase 3: Artifact Generation & Extraction[/bold magenta]")
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        artifacts = [
            ("01_executive_summary.md", "notebook_query", "Create a Level 10 Executive Briefing..."),
            ("02_inversion_logic.md", "notebook_query", "Generate a comprehensive Inversion Logic Report..."),
            ("03_core_analysis.md", "notebook_query", "Write the Phase-driven Core Analysis..."),
            ("04_publication_draft.md", "notebook_query", "Transform findings into Zenodo ready format..."),
            ("05_meta_analysis.md", "notebook_query", "Write a Recursive Meta-Analysis section..."),
        ]

        for filename, action, query in artifacts:
            console.print(f"  [>] Generating {filename}...")
            await self._mcp_dispatch(action, {
                "notebook_id": self.notebook_id,
                "query": query
            })
            # Write dummy data to the directory
            path = os.path.join(self.output_dir, filename)
            with open(path, "w") as f:
                f.write(f"# Simulated Content for {filename}\nGenerated for topic: {self.topic}")
        
        # Audio Artifact
        console.print(f"  [>] Generating audio_briefing.mp3...")
        await self._mcp_dispatch("studio_create", {
            "notebook_id": self.notebook_id,
            "artifact_type": "audio",
            "audio_format": "deep_dive"
        })
        # Note: We simulate a success here and assume a placeholder/actual mp3 is moved later.
        console.print("  [+] All artifacts compiled.\n")

    async def _phase_4_indexing(self):
        console.print("[bold magenta]Phase 4: Indexing[/bold magenta]")
        console.print("  [>] Compiling 00_INDEX.md...")
        path = os.path.join(self.output_dir, "00_INDEX.md")
        with open(path, "w") as f:
            f.write(f"# Sovereign Intel Index\nTopic: {self.topic}\nStatus: Comprehensive")
        console.print("  [+] Index built.\n")

    async def _phase_5_dashboard(self):
        console.print("[bold magenta]Phase 5: The Meta-Cognitive Dashboard[/bold magenta]")
        # The meta-skill mentions to move the index.html from sovereign_intel_systems 
        # to the newly created directory. We'll simulate its creation.
        console.print("  [>] Constructing glassmorphic HTML interface...")
        
        src_dashboard = "index.html" # Assume it exists in the current working dir where launched
        dst_dashboard = os.path.join(self.output_dir, "index.html")
        
        if os.path.exists(src_dashboard):
            with open(src_dashboard, "r") as f:
                content = f.read()
            with open(dst_dashboard, "w") as f:
                f.write(content)
            console.print(f"  [+] Dashboard injected into {self.output_dir}.")
        else:
            console.print("[yellow]  [!] 'index.html' template not found in current directory. Creating placeholder.[/yellow]")
            with open(dst_dashboard, "w") as f:
                 f.write(f"<html><body><h1>Dashboard Placeholder for {self.topic}</h1></body></html>")

    async def _phase_6_deployment(self):
        console.print("\n[bold magenta]Phase 6: Live Deployment (Cloudflare)[/bold magenta]")
        console.print("  [>] Finding open port for local server...")
        
        # Find an open port
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
        sock.close()
        
        console.print(f"  [>] Launching local dashboard server on port {port}...")
        
        # Start Python HTTP Server
        http_server = subprocess.Popen(
            ["python3", "-m", "http.server", str(port)],
            cwd=self.output_dir,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        await asyncio.sleep(1) # Wait for server to boot
        
        console.print("  [>] Initiating Cloudflare Tunnel mapping...")
        
        # Start Cloudflared Tunnel
        tunnel_process = subprocess.Popen(
            ["cloudflared", "tunnel", "--url", f"http://127.0.0.1:{port}"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        
        tunnel_url = None
        console.print("  [>] Awaiting tunnel connection resolution...")
        
        # Parse the output to find the trycloudflare URL
        start_time = time.time()
        while time.time() - start_time < 30: # 30s timeout
            line = tunnel_process.stdout.readline()
            if not line:
                await asyncio.sleep(0.1)
                continue
                
            match = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com", line)
            if match:
                tunnel_url = match.group(0)
                break
                
        if tunnel_url:
            console.print(f"[bold green]  [+] Dashboard successfully broadcasted live at:[/bold green] [bold cyan underline]{tunnel_url}[/bold cyan underline]")
            console.print("\n[dim]Note: Both the HTTP server and Cloudflared Tunnel are running as background processes in this session.\nTo terminate them, end this script (Ctrl+C).[/dim]")
            
            # Keep the main script alive to keep the subprocesses running
            try:
                while True:
                    await asyncio.sleep(1)
            except KeyboardInterrupt:
                console.print("\n[bold yellow]Shutting down tunnels and servers...[/bold yellow]")
                http_server.terminate()
                tunnel_process.terminate()
                console.print("Shutdown complete.")
                
        else:
            console.print("[bold red]  [!] Failed to extract Cloudflare tunnel URL within timeout.[/bold red]")
            http_server.terminate()
            tunnel_process.terminate()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Sovereign Pipeline Orchestrator")
    parser.add_argument("topic", type=str, help="The research topic/target.")
    args = parser.parse_args()

    pipeline = SovereignPipeline(args.topic)
    asyncio.run(pipeline.run())
