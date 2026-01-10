<div align="center">
  <h1>🚀 Python Flask Redis Application</h1>
  <p><strong>A production-ready, cloud-native web application demonstrating modern DevOps practices</strong></p>
  
  [![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
  [![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
  [![Redis](https://img.shields.io/badge/Redis-5.0.1-red.svg)](https://redis.io/)
  [![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
  [![Terraform](https://img.shields.io/badge/Terraform-AWS-purple.svg)](https://www.terraform.io/)
  [![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
</div>

---

## 📋 Table of Contents

- [Introduction](#-introduction)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Running the Project](#-running-the-project)
- [Environment Configuration](#-environment-configuration)
- [Project Structure](#-project-structure)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Monitoring](#-monitoring)
- [Contributing](#-contributing)
- [License](#-license)
- [Roadmap](#-roadmap)

---

## 🌟 Introduction

**Python Flask Redis Application** is a lightweight, scalable web application that demonstrates modern DevOps and cloud-native development practices. Built with Flask and Redis, this project showcases containerization, infrastructure as code, monitoring, and deployment strategies suitable for production environments.

Perfect for:
- Learning DevOps fundamentals with a real-world application
- Understanding containerization and orchestration workflows
- Implementing observability with Prometheus and Grafana
- Practicing infrastructure provisioning with Terraform on AWS
- Building microservices architectures

---

## ✨ Key Features

### 🎯 Core Functionality
- **RESTful API** with Flask web framework
- **Redis integration** for high-performance caching and session management
- **Health check endpoints** for container orchestration readiness
- **Environment-based configuration** following 12-factor app principles

### 🐳 Containerization
- **Docker support** with multi-stage builds for optimized images
- **Docker Compose** orchestration for local development
- **Alpine-based images** for minimal footprint

### 📊 Observability Stack
- **Prometheus** metrics collection and monitoring
- **Grafana** dashboards for visualization
- **Node Exporter** for system metrics
- Health and readiness probes

### ☁️ Cloud Infrastructure
- **Terraform IaC** for AWS resource provisioning
- **VPC networking** with security groups
- **EC2 deployment** with automated setup
- **Infrastructure state management**

### 🧪 Testing & Quality
- **Pytest integration** for automated testing
- **CI/CD ready** architecture
- Health check validation

---

## 🏗️ Architecture

### System Overview

```mermaid
graph TB
    subgraph "AWS Cloud"
        subgraph "VPC"
            subgraph "Public Subnet"
                EC2[EC2 Instance<br/>Ubuntu 24.04]
            end
            SG[Security Group<br/>Ports: 80, 3000, 9090]
        end
        IGW[Internet Gateway]
    end
    
    subgraph "Docker Containers on EC2"
        Web[Flask App<br/>:5000]
        Redis[(Redis DB<br/>:6379)]
        Prom[Prometheus<br/>:9090]
        Graf[Grafana<br/>:3000]
        Node[Node Exporter<br/>:9100]
    end
    
    User[Users] -->|HTTP/HTTPS| IGW
    IGW --> SG
    SG --> EC2
    EC2 --> Web
    Web -->|Cache/Session| Redis
    Prom -->|Scrapes| Web
    Prom -->|Scrapes| Node
    Graf -->|Query| Prom
    
    style Web fill:#2ecc71
    style Redis fill:#e74c3c
    style Prom fill:#e67e22
    style Graf fill:#f39c12
    style EC2 fill:#3498db
```

### Application Flow

```mermaid
sequenceDiagram
    participant User
    participant Flask as Flask App
    participant Redis as Redis Cache
    
    User->>Flask: GET /
    Flask->>Redis: INCR hits
    Redis-->>Flask: Return count
    Flask-->>User: Response with visit count
    
    User->>Flask: GET /health
    Flask-->>User: {"status": "ok"}
```

### Container Architecture

```mermaid
graph LR
    subgraph "Docker Network: devops-network"
        A[web-app<br/>Port: 80→5000] 
        B[redis-db<br/>Port: 6379]
        C[prometheus<br/>Port: 9090]
        D[grafana<br/>Port: 3000]
        E[node-exporter<br/>Port: 9100]
    end
    
    A -->|depends_on| B
    C -->|scrapes| A
    C -->|scrapes| E
    D -->|queries| C
    
    style A fill:#3498db
    style B fill:#e74c3c
    style C fill:#e67e22
    style D fill:#f39c12
    style E fill:#9b59b6
```

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python** 3.11 or higher
- **Docker** 20.10 or higher
- **Docker Compose** 2.0 or higher
- **Terraform** 1.0+ (for AWS deployment)
- **AWS CLI** configured (for cloud deployment)
- **Git** for version control

### Quick Check

```bash
python --version    # Should be 3.11+
docker --version    # Should be 20.10+
docker-compose --version
terraform --version
aws --version
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/PythonFlask-Redis.git
cd PythonFlask-Redis
```

### 2. Set Up Python Environment

**Using Virtual Environment (Recommended)**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Windows (CMD)
.\venv\Scripts\activate.bat

# Linux/MacOS
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
pip list
# Should show: flask, redis, pytest
```

---

## 🏃 Running the Project

### Option 1: Local Development (Python)

**Start Redis locally:**
```bash
# Using Docker
docker run -d -p 6379:6379 --name redis redis:alpine

# Or install Redis locally and start it
```

**Run the Flask application:**
```bash
python app.py
```

**Access the application:**
- Main app: http://localhost:5000
- Health check: http://localhost:5000/health

### Option 2: Docker Compose (Recommended)

**Start all services:**
```bash
docker-compose up -d
```

**View logs:**
```bash
docker-compose logs -f
```

**Access services:**
- **Flask App**: http://localhost:80
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090
- **Health Check**: http://localhost:80/health

**Stop services:**
```bash
docker-compose down
```

**Stop and remove volumes:**
```bash
docker-compose down -v
```

### Option 3: Build and Run Docker Image

**Build the image:**
```bash
docker build -t devops-flask-app:latest .
```

**Run the container:**
```bash
docker run -d \
  -p 5000:5000 \
  -e REDIS_HOST=host.docker.internal \
  --name flask-app \
  devops-flask-app:latest
```

---

## ⚙️ Environment Configuration

### Environment Variables

The application supports configuration through environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `REDIS_HOST` | `localhost` | Redis server hostname |
| `REDIS_PORT` | `6379` | Redis server port |
| `REDIS_PASSWORD` | `None` | Redis authentication password |

### Configuration Examples

**Development (.env file):**
```bash
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=
```

**Docker Compose:**
```yaml
environment:
  - REDIS_HOST=redis-db
  - REDIS_PORT=6379
```

**Kubernetes:**
```yaml
env:
  - name: REDIS_HOST
    value: "redis-service"
  - name: REDIS_PASSWORD
    valueFrom:
      secretKeyRef:
        name: redis-secret
        key: password
```

**Production (AWS EC2):**
```bash
export REDIS_HOST=redis-cluster.example.com
export REDIS_PORT=6379
export REDIS_PASSWORD=secure_password_here
```

---

## 📁 Project Structure

```
PythonFlask-Redis/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container image definition
├── docker-compose.yml          # Multi-container orchestration
├── README.md                   # Project documentation
│
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── test_app.py            # Application tests
│   └── __pycache__/
│
├── terraform/                  # Infrastructure as Code
│   ├── main.tf                # Main infrastructure resources
│   ├── network.tf             # VPC and networking
│   ├── provider.tf            # AWS provider configuration
│   ├── variables.tf           # Input variables
│   ├── outputs.tf             # Output values
│   ├── userdata.sh            # EC2 initialization script
│   ├── terraform.tfstate      # State file (local)
│   └── terraform.tfstate.backup
│
└── __pycache__/               # Python cache files
```

### Key Files Explained

- **app.py**: Core application with Flask routes and Redis integration
- **requirements.txt**: Pinned dependencies for reproducible builds
- **Dockerfile**: Multi-stage build for optimized container images
- **docker-compose.yml**: Complete stack with monitoring (Prometheus, Grafana)
- **terraform/**: AWS infrastructure provisioning scripts
- **tests/**: Pytest test suite for quality assurance

---

## 🧪 Testing

### Run Unit Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_app.py

# Run with coverage report
pytest --cov=app tests/
```

### Manual Testing

**Test the main endpoint:**
```bash
curl http://localhost:80/
# Expected: Hello DevOps! This site has been visited X times.
```

**Test health endpoint:**
```bash
curl http://localhost:80/health
# Expected: {"status":"ok"}
```

**Test Redis connectivity:**
```bash
docker exec -it devops-redis-db redis-cli
> GET hits
> KEYS *
> EXIT
```

---

## 🌐 Deployment

### AWS Deployment with Terraform

**1. Configure AWS Credentials:**
```bash
aws configure
# Enter: Access Key ID, Secret Access Key, Region (e.g., ap-southeast-1)
```

**2. Initialize Terraform:**
```bash
cd terraform
terraform init
```

**3. Review Infrastructure Plan:**
```bash
terraform plan
```

**4. Deploy Infrastructure:**
```bash
terraform apply
# Type 'yes' to confirm
```

**5. Get Outputs:**
```bash
terraform output
# Shows: public IP, instance ID, etc.
```

**6. Access Application:**
```bash
# Get public IP
INSTANCE_IP=$(terraform output -raw instance_public_ip)

# Access application
curl http://$INSTANCE_IP
```

### Deployed Architecture

The Terraform configuration provisions:

- **VPC** with CIDR 10.0.0.0/16
- **Public Subnet** with CIDR 10.0.1.0/24
- **Internet Gateway** for public access
- **Security Group** allowing:
  - Port 80 (HTTP)
  - Port 3000 (Grafana)
  - Port 9090 (Prometheus)
  - Port 22 (SSH)
- **EC2 Instance** (t2.micro) running Ubuntu 24.04
- **Automated Setup** via user data script

### Destroy Infrastructure

```bash
cd terraform
terraform destroy
# Type 'yes' to confirm
```

---

## 📊 Monitoring

### Prometheus Metrics

**Access Prometheus UI:**
http://localhost:9090

**Key Metrics:**
- Application health status
- System CPU, memory, disk usage (via Node Exporter)
- Container metrics

**Example Queries:**
```promql
# CPU Usage
100 - (avg by(instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Memory Usage
node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes * 100

# HTTP Request Rate
rate(flask_http_request_total[5m])
```

### Grafana Dashboards

**Access Grafana:**
- URL: http://localhost:3000
- Username: `admin`
- Password: `admin`

**Setup Steps:**
1. Add Prometheus as data source: http://prometheus:9090
2. Import dashboard ID: 1860 (Node Exporter Full)
3. Create custom dashboards for Flask metrics

---

## 🤝 Contributing

We welcome contributions from the community! Here's how you can help:

### Ways to Contribute

- 🐛 Report bugs and issues
- 💡 Suggest new features
- 📖 Improve documentation
- 🔧 Submit pull requests
- ⭐ Star the repository

### Development Workflow

**1. Fork and Clone:**
```bash
git clone https://github.com/yourusername/PythonFlask-Redis.git
cd PythonFlask-Redis
```

**2. Create a Feature Branch:**
```bash
git checkout -b feature/amazing-feature
```

**3. Make Your Changes:**
- Write clean, documented code
- Follow PEP 8 style guide for Python
- Add tests for new features

**4. Test Your Changes:**
```bash
pytest
docker-compose up --build
```

**5. Commit and Push:**
```bash
git add .
git commit -m "feat: add amazing feature"
git push origin feature/amazing-feature
```

**6. Create Pull Request:**
- Provide clear description of changes
- Reference any related issues
- Wait for code review

### Code Style Guidelines

- **Python**: Follow PEP 8
- **Commits**: Use conventional commits (feat, fix, docs, etc.)
- **Documentation**: Update README for significant changes
- **Tests**: Maintain >80% code coverage

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🗺️ Roadmap

### ✅ Completed
- [x] Basic Flask application with Redis
- [x] Docker containerization
- [x] Docker Compose orchestration
- [x] Prometheus and Grafana monitoring
- [x] Terraform AWS infrastructure
- [x] Health check endpoints
- [x] Unit testing with Pytest

### 🚧 In Progress
- [ ] Kubernetes deployment manifests
- [ ] Helm charts for easy deployment
- [ ] CI/CD pipeline (GitHub Actions)

### 📅 Planned Features

**Q1 2026**
- [ ] Redis clustering for high availability
- [ ] JWT authentication
- [ ] Rate limiting middleware
- [ ] API versioning
- [ ] Swagger/OpenAPI documentation

**Q2 2026**
- [ ] PostgreSQL integration
- [ ] Background task processing with Celery
- [ ] WebSocket support
- [ ] Multi-region deployment

**Q3 2026**
- [ ] Service mesh integration (Istio)
- [ ] Advanced monitoring with Jaeger tracing
- [ ] Auto-scaling configuration
- [ ] Blue-green deployment strategy

**Q4 2026**
- [ ] Machine learning integration
- [ ] GraphQL API
- [ ] Mobile app integration
- [ ] Advanced analytics dashboard

### 🎯 Long-term Vision
- Multi-cloud support (AWS, Azure, GCP)
- Serverless deployment option
- Edge computing capabilities
- Real-time collaboration features

---

## 🙏 Acknowledgments

- Flask team for the excellent web framework
- Redis team for the high-performance data store
- Prometheus and Grafana communities for monitoring tools
- HashiCorp for Terraform
- AWS for cloud infrastructure

---

## 📞 Support

Need help? Here are some resources:

- **Documentation**: You're reading it! 📚
- **Issues**: [GitHub Issues](https://github.com/yourusername/PythonFlask-Redis/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/PythonFlask-Redis/discussions)
- **Email**: support@example.com

---

<div align="center">
  <p>Made with ❤️ by the DevOps Community</p>
  <p>
    <a href="#-table-of-contents">Back to Top ⬆️</a>
  </p>
</div>