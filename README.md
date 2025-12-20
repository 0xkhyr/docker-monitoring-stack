# Docker Monitoring Stack

A comprehensive monitoring solution for Docker containers using Prometheus, Grafana, and various exporters. This stack provides real-time metrics collection, visualization, and alerting for both host and container resources.

## Features

- **Host Monitoring**: CPU, memory, disk, and network metrics via Node Exporter
- **Container Monitoring**: Resource usage and performance metrics via cAdvisor
- **Service Availability**: HTTP endpoint monitoring via Blackbox Exporter
- **Visualization**: Pre-built Grafana dashboards with automatic provisioning
- **Alerting**: Proactive alerts via Alertmanager with webhook notifications
- **Easy Setup**: Full stack deployable with a single `docker-compose up` command

## Architecture

The monitoring stack consists of the following services:

- **Prometheus**: Metrics collection and storage engine
- **Grafana**: Visualization and dashboarding platform
- **Node Exporter**: Host system metrics exporter
- **cAdvisor**: Container metrics exporter
- **Blackbox Exporter**: HTTP/HTTPS endpoint probing
- **Alertmanager**: Alert routing and notification handler
- **Webhook**: Custom alert receiver service
- **Nginx**: Sample web service for monitoring demonstration

All services are interconnected via a custom Docker bridge network named `monitoring`.

## Prerequisites

- Docker Engine (version 20.10 or later)
- Docker Compose (version 2.0 or later)
- Linux host (recommended for full metrics access)

## Quick Start

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd docker-monitoring-stack
   ```

2. **Start the stack**:
   ```bash
   docker-compose up -d
   ```

3. **Verify all services are running**:
   ```bash
   docker-compose ps
   ```

4. **Access the web interfaces**:
   - Prometheus: http://localhost:9090
   - Grafana: http://localhost:3000 (default credentials: `admin`/`admin`)
   - Alertmanager: http://localhost:9093
   - Nginx: http://localhost:8081

## Services Overview

### Prometheus (Port 9090)
Core monitoring system that scrapes metrics from all exporters every 15 seconds. Evaluates alerting rules and forwards alerts to Alertmanager.

### Grafana (Port 3000)
Visualization platform with two pre-built dashboards:
- **Global Overview**: Host-level metrics (CPU, RAM, disk, network)
- **Per-Container**: Individual container resource usage and restarts

### Node Exporter (Port 9100)
Exports hardware and OS metrics from the host system including CPU, memory, disk I/O, and network statistics.

### cAdvisor (Port 8080)
Analyzes resource usage and performance characteristics of running containers.

### Blackbox Exporter (Port 9115)
Probes HTTP endpoints to check availability and response time. Configured to monitor the Nginx service.

### Alertmanager (Port 9093)
Handles alerts from Prometheus, managing deduplication, grouping, and routing to the webhook receiver.

### Webhook (Port 5001)
Custom Python Flask application that receives and logs alerts from Alertmanager.

### Nginx (Port 8081)
Sample web service used as a target for blackbox monitoring demonstrations.

## Configuration

### Prometheus Configuration
Located in `prometheus/prometheus.yml`, this file defines:
- Scrape targets and intervals
- Alert rule files
- Alertmanager endpoints

### Alert Rules
Defined in `prometheus/alert-rules.yml`, including alerts for:
- High CPU usage
- Low memory availability
- Service downtime
- Container restarts

### Alertmanager Configuration
Located in `prometheus/alertmanager.yml`, defines routing and receivers for alerts.

### Grafana Provisioning
- Datasources: `grafana/provisioning/datasources/`
- Dashboards: `grafana/provisioning/dashboards/`

## Dashboards

### Global Overview Dashboard
Provides comprehensive host system monitoring:
- CPU usage (user, system, iowait, idle)
- Memory usage (used, cached, buffered, free)
- Disk space utilization
- Network traffic per interface
- System load and uptime
- HTTP probe status and duration

### Per-Container Dashboard
Detailed container-level insights:
- CPU usage per container
- Memory usage per container
- Network I/O per container
- Container restart counts
- Container uptime
- Total container count

## Alerting

The stack includes pre-configured alerts for common issues:

- **HighCPUUsage**: Fires when CPU usage exceeds 80% for 5 minutes
- **LowMemory**: Fires when available memory drops below 20%
- **ServiceDown**: Fires when Nginx becomes unreachable
- **ContainerRestarting**: Fires when a container restarts frequently

### Testing Alerts

Trigger a test alert by stopping the Nginx service:

```bash
docker-compose stop nginx
```

Check alert delivery in the webhook logs:

```bash
docker-compose logs webhook
```

Restore the service:

```bash
docker-compose start nginx
```

## Project Structure

```
docker-monitoring-stack/
├── docker-compose.yml           # Service definitions
├── prometheus/
│   ├── prometheus.yml          # Prometheus configuration
│   ├── alert-rules.yml         # Alert rule definitions
│   ├── alertmanager.yml        # Alertmanager configuration
│   └── blackbox.yml            # Blackbox exporter modules
├── grafana/
│   └── provisioning/
│       ├── datasources/        # Prometheus datasource config
│       └── dashboards/         # Dashboard JSON files
├── exporters/
│   └── webhook/
│       ├── app.py             # Webhook receiver application
│       ├── Dockerfile         # Webhook container image
│       └── requirements.txt   # Python dependencies
└── docs/                       # Documentation and reports
```

## Useful Commands

**View all running containers**:
```bash
docker-compose ps
```

**View logs for a specific service**:
```bash
docker-compose logs <service-name>
```

**Follow logs in real-time**:
```bash
docker-compose logs -f <service-name>
```

**Restart a specific service**:
```bash
docker-compose restart <service-name>
```

**Stop the entire stack**:
```bash
docker-compose down
```

**Stop and remove all volumes (⚠️ deletes all metrics data)**:
```bash
docker-compose down -v
```

**Rebuild and restart a service**:
```bash
docker-compose up -d --build <service-name>
```

## Monitoring Metrics Examples

### Prometheus Queries

Check CPU idle time:
```promql
rate(node_cpu_seconds_total{mode="idle"}[5m])
```

Container memory usage:
```promql
container_memory_usage_bytes{name!=""}
```

Network receive rate:
```promql
rate(node_network_receive_bytes_total[5m])
```

HTTP probe success:
```promql
probe_success{job="blackbox"}
```

## Troubleshooting

### Services not starting
Check logs for the specific service:
```bash
docker-compose logs <service-name>
```

### Prometheus targets down
1. Access Prometheus UI at http://localhost:9090
2. Go to Status → Targets
3. Check error messages for down targets
4. Verify network connectivity between services

### Grafana dashboards not showing data
1. Verify Prometheus datasource in Grafana (Configuration → Data Sources)
2. Test the connection to Prometheus
3. Check that Prometheus is collecting metrics (Status → Targets)

### cAdvisor not collecting metrics on Linux
Ensure `/dev/kmsg` device is accessible. If running on newer Linux kernels, you may need to adjust device permissions.

## License

This project is provided as-is for educational and monitoring purposes.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
