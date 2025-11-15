"""
Observability System for AI Career Co-Pilot
This module handles logging, tracing, and metrics collection.
"""

import logging
import time
from typing import Dict, Any, List
from functools import wraps
from datetime import datetime
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MetricsCollector:
    """Collects and manages system metrics."""
    
    def __init__(self):
        self.metrics = {}
        
    def increment_counter(self, name: str, value: int = 1):
        """Increment a counter metric."""
        if name not in self.metrics:
            self.metrics[name] = {
                "type": "counter",
                "value": 0,
                "timestamps": []
            }
        self.metrics[name]["value"] += value
        self.metrics[name]["timestamps"].append(datetime.now().isoformat())
        
    def record_gauge(self, name: str, value: float):
        """Record a gauge metric."""
        self.metrics[name] = {
            "type": "gauge",
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
        
    def record_histogram(self, name: str, value: float):
        """Record a histogram metric."""
        if name not in self.metrics:
            self.metrics[name] = {
                "type": "histogram",
                "values": [],
                "timestamps": []
            }
        self.metrics[name]["values"].append(value)
        self.metrics[name]["timestamps"].append(datetime.now().isoformat())
        
    def get_metrics(self) -> Dict[str, Any]:
        """Get all collected metrics."""
        return self.metrics

class Tracer:
    """Handles distributed tracing for agent interactions."""
    
    def __init__(self):
        self.traces = []
        
    def start_trace(self, trace_id: str, operation: str, metadata: Dict[str, Any] | None = None) -> str:
        """Start a new trace."""
        trace = {
            "trace_id": trace_id,
            "operation": operation,
            "start_time": time.time(),
            "metadata": metadata or {},
            "spans": []
        }
        self.traces.append(trace)
        logger.info(f"Started trace {trace_id} for operation {operation}")
        return trace_id
        
    def end_trace(self, trace_id: str):
        """End a trace."""
        for trace in self.traces:
            if trace["trace_id"] == trace_id:
                trace["end_time"] = time.time()
                trace["duration"] = trace["end_time"] - trace["start_time"]
                logger.info(f"Ended trace {trace_id}, duration: {trace['duration']:.4f}s")
                break
                
    def add_span(self, trace_id: str, span_name: str, duration: float):
        """Add a span to a trace."""
        for trace in self.traces:
            if trace["trace_id"] == trace_id:
                trace["spans"].append({
                    "name": span_name,
                    "duration": duration,
                    "timestamp": datetime.now().isoformat()
                })
                break

# Global instances
metrics_collector = MetricsCollector()
tracer = Tracer()

def log_interaction(agent_name: str, interaction_type: str, details: Dict[str, Any]):
    """Log an agent interaction."""
    log_entry = {
        "agent": agent_name,
        "type": interaction_type,
        "details": details,
        "timestamp": datetime.now().isoformat()
    }
    logger.info(f"Agent Interaction: {json.dumps(log_entry)}")

def trace_execution(operation_name: str):
    """Decorator to trace function execution."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            trace_id = f"{operation_name}_{int(time.time()*1000000)}"
            tracer.start_trace(trace_id, operation_name)
            start_time = time.time()
            
            try:
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                logger.error(f"Error in {operation_name}: {str(e)}")
                raise
            finally:
                duration = time.time() - start_time
                tracer.end_trace(trace_id)
                tracer.add_span(trace_id, operation_name, duration)
                metrics_collector.record_histogram("operation_duration", duration)
        return wrapper
    return decorator

# Helper functions
def increment_metric(name: str, value: int = 1):
    """Increment a metric."""
    metrics_collector.increment_counter(name, value)

def record_gauge(name: str, value: float):
    """Record a gauge metric."""
    metrics_collector.record_gauge(name, value)

def get_system_metrics() -> Dict[str, Any]:
    """Get all system metrics."""
    return metrics_collector.get_metrics()

def get_traces() -> List[Dict[str, Any]]:
    """Get all traces."""
    return tracer.traces