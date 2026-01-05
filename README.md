# 🗺️ API Cartographer

> **Map, analyze, and document any API from your terminal**

API Cartographer is a powerful TUI (Text User Interface) tool that automatically discovers, maps, and analyzes REST APIs. No more writing curl commands or guessing endpoints—let Cartographer explore the API landscape for you.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## ✨ Features

### 🔍 Intelligent API Discovery
- **Auto-crawl** APIs by following response links and patterns
- **AI-powered endpoint prediction** using Claude/GPT to guess RESTful patterns
- **Import** from OpenAPI/Swagger specs, Postman collections, or cURL commands
- **Manual exploration** mode for locked-down APIs

### 🗺️ Visual API Mapping
- Interactive **tree/graph visualization** of API structure
- **Relationship detection** between endpoints and resources
- **Color-coded** by HTTP method, status, and performance
- Navigate the entire API from a bird's-eye view

### 📊 Deep Analysis
- **Schema inference** - automatically detect field types, required fields, and patterns
- **Performance metrics** - response times, packet sizes, and percentiles
- **Rate limit detection** - discover limits from headers and behavior
- **Error pattern analysis** - track common failure modes
- **Authentication mapping** - identify auth requirements per endpoint

### 📝 Auto-Documentation
- Generate **comprehensive Markdown docs** with examples
- Export to **OpenAPI 3.0 specs**
- Create **Postman collections** for team sharing
- Publish **interactive HTML reports**
- Save raw analysis as JSON/YAML

### 💾 Request Management
- **Import/Export** requests in multiple formats (cURL, HAR, Postman)
- **Request history** with full replay capability
- **Environment variables** for different stages (dev/staging/prod)
- **Collections** to organize related endpoints

## 🚀 Quick Start

### Installation

```bash
pip install api-cartographer
```

Or install from source:

```bash
git clone https://github.com/kendrickolori/api-cartographer.git
cd api-cartographer
pip install -e .
```

### Basic Usage

**Start exploring an API:**

```bash
cartographer explore https://api.github.com
```

**Import an OpenAPI spec:**

```bash
cartographer import openapi.yaml
```

**Load a saved mapping:**

```bash
cartographer load github-api-map.json
```

### TUI Controls

- `Space` - Start/pause crawler
- `Enter` - Execute selected request
- `Tab` - Switch between views (Tree, Analytics, Request, Response)
- `A` - Add endpoint manually
- `E` - Export documentation
- `P` - AI-predict endpoints
- `S` - Save current mapping
- `Q` - Quit

## 🎯 Use Cases

### Reverse Engineering APIs
Exploring an undocumented third-party API? Cartographer discovers endpoints, infers schemas, and generates documentation automatically.

### API Migration Planning
Compare two versions of an API side-by-side to identify breaking changes and plan your migration strategy.

### QA & Testing
Ensure complete endpoint coverage by visualizing your entire API surface and identifying untested paths.

### Performance Monitoring
Track response times and identify slow endpoints before they become production problems.

### Team Onboarding
Generate up-to-date documentation that actually reflects API behavior, not stale specs.

## 📖 Example Workflow

```bash
# 1. Start with a base URL
cartographer explore https://api.example.com

# 2. Let AI predict common endpoints
# Press 'P' in the TUI to enable AI prediction

# 3. Crawler discovers:
#    GET  /users
#    GET  /users/{id}
#    POST /users
#    GET  /users/{id}/posts
#    GET  /posts
#    ... and more

# 4. Analyze response patterns
# View inferred schemas, performance metrics, rate limits

# 5. Export documentation
# Press 'E' to export as Markdown, OpenAPI, or HTML

# 6. Save the mapping
# Press 'S' to save for later use
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         Textual TUI Interface           │
├─────────────────────────────────────────┤
│  Tree View  │  Analytics  │  Requests   │
├─────────────────────────────────────────┤
│           Crawler Engine                │
│  ┌──────────┬──────────┬─────────────┐ │
│  │ Discovery│ AI Predict│  Parser     │ │
│  └──────────┴──────────┴─────────────┘ │
├─────────────────────────────────────────┤
│          Analysis Engine                │
│  ┌──────────┬──────────┬─────────────┐ │
│  │  Schema  │  Perf    │  Patterns   │ │
│  └──────────┴──────────┴─────────────┘ │
├─────────────────────────────────────────┤
│         Storage (SQLite)                │
└─────────────────────────────────────────┘
```

## 🛠️ Configuration

Create a `.cartographer.yaml` in your project:

```yaml
# AI Provider (optional)
ai:
  provider: anthropic  # or 'openai'
  api_key: ${ANTHROPIC_API_KEY}
  model: claude-sonnet-4-20250514

# Crawler settings
crawler:
  max_depth: 5
  rate_limit: 10  # requests per second
  timeout: 30
  follow_redirects: true
  
# Analysis
analysis:
  infer_schemas: true
  track_performance: true
  detect_rate_limits: true

# Export defaults
export:
  format: markdown
  include_examples: true
  include_schemas: true
```

## 📦 Export Formats

### Markdown Documentation
```bash
cartographer export --format markdown --output api-docs.md
```

### OpenAPI 3.0 Specification
```bash
cartographer export --format openapi --output openapi.yaml
```

### Postman Collection
```bash
cartographer export --format postman --output collection.json
```

### Interactive HTML Report
```bash
cartographer export --format html --output report.html
```

### Raw JSON Analysis
```bash
cartographer export --format json --output analysis.json
```

## 🤖 AI-Powered Features

When configured with an AI provider (Claude or GPT), Cartographer can:

- **Predict endpoints** based on RESTful conventions
- **Suggest query parameters** from similar APIs
- **Infer authentication flows** from response patterns
- **Generate human-readable descriptions** for endpoints
- **Detect API design patterns** (pagination, filtering, sorting)

## 🔐 Security & Privacy

- **API keys never stored in plaintext** - use environment variables
- **Local-first** - all data stored on your machine
- **Optional cloud export** - you control what gets shared
- **Request sanitization** - removes sensitive headers before saving

## 🗺️ Roadmap

### v0.1.0 - MVP (Current)
- [x] Basic TUI interface
- [x] Manual endpoint management
- [x] Request/response handling
- [x] Schema inference
- [x] Markdown export

### v0.2.0 - Crawler
- [ ] Auto-discovery engine
- [ ] OpenAPI spec import
- [ ] Basic relationship mapping
- [ ] SQLite persistence

### v0.3.0 - AI Integration
- [ ] Claude/GPT endpoint prediction
- [ ] Pattern recognition
- [ ] Smart suggestions

### v0.4.0 - Advanced Analysis
- [ ] Performance profiling
- [ ] Rate limit detection
- [ ] Error pattern analysis
- [ ] Compression analysis

### v0.5.0 - Publishing
- [ ] HTML report generation
- [ ] OpenAPI export
- [ ] Postman collection export
- [ ] Multiple format support

### v1.0.0 - Production Ready
- [ ] WebSocket support
- [ ] GraphQL analysis
- [ ] API diffing
- [ ] Team collaboration features

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) first.

```bash
# Setup development environment
git clone https://github.com/yourusername/api-cartographer.git
cd api-cartographer
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -e ".[dev]"

# Run tests
pytest

# Run with hot reload
textual run --dev api_cartographer/app.py
```

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Textual](https://textual.textualize.io/) by Textualize
- Inspired by Postman, Insomnia, and httpie
- AI capabilities powered by Anthropic Claude

## 💬 Support

- 🐛 [Issue Tracker](https://github.com/kendrickolori/api-cartographer/issues)
- 💬 [Discussions](https://github.com/kendrickolori/api-cartographer/discussions)

---

**Made with ❤️ by [@kendrickolori](https://github.com/kendrickolori) for developers who hate writing curl commands**
