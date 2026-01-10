# API Cartographer

## System Overview

API Cartographer is a specialized terminal user interface (TUI) built on the Textual framework. It is designed for the systematic discovery, mapping, and analysis of RESTful web services. By automating the exploration of API surfaces, it provides engineers with high-fidelity structural data and documentation without the overhead of manual testing.

## Core Functionality

### Discovery and Ingress
* **Recursive Crawling**: Programmatically traverses API structures by analyzing response bodies and URI patterns.
* **Predictive Analysis**: Integrates with LLMs (Claude/GPT) to extrapolate potential endpoints based on REST conventions.
* **Legacy Ingestion**: Supports importing from OpenAPI/Swagger, Postman Collections, and cURL commands.

### Visualization and Mapping
* **Hierarchical Views**: Renders interactive tree and graph visualizations of the API resource tree.
* **State Detection**: Provides real-time visual status of HTTP methods, response codes, and endpoint health.
* **Resource Mapping**: Identifies logical relationships between disparate endpoints.

### Technical Profiling
* **Schema Inference**: Automatically derives field types and validation constraints from live JSON/XML payloads.
* **Performance Metrics**: Aggregates latency data and payload sizes to identify bottlenecks.
* **Constraint Detection**: Analyzes headers and behavior to map rate limits and authentication requirements.

## Architecture

The system follows a decoupled architecture to ensure UI responsiveness during intensive network operations:

* **View Layer**: Built with Textual for high-performance terminal rendering.
* **Async Engine**: Utilizes httpx and asyncio for non-blocking concurrent API exploration.
* **Storage Layer**: SQLite persistence for historical mapping and session state.

## Development

```bash
git clone https://github.com/kendrickolori/api-cartographer.git
cd api-cartographer
uv sync
uv run main.py
```

## Operational Roadmap

### Phase 1: Foundation
* Development of the core TUI event loop and basic HTTP client.
* Implementation of the SQLite persistence layer for session management.

### Phase 2: Intelligence
* Integration of the recursive crawler and schema inference logic.
* Development of the LLM-driven endpoint prediction module.

### Phase 3: Analysis and Reporting
* Implementation of performance profiling and error pattern recognition.
* Export modules for OpenAPI 3.0, Markdown, and Postman formats.

## License

MIT License. Developed and maintained by Kendrick Olori.
