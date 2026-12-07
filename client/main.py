import grpc
import sys
from datetime import datetime

sys.path.append("./generated")
import service_pb2
import service_pb2_grpc

def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.MonitorServiceStub(channel)
        
        response = stub.Ping(service_pb2.PingRequest(client_id="worker-01"))
        print("Unary Response:", response.status)
        
        print("Streaming live hardware metrics (Press Ctrl+C to stop)...")
        try:
            for update in stub.StreamMetrics(service_pb2.MetricRequest(interval_seconds=1)):
                readable_time = datetime.fromtimestamp(update.timestamp).strftime("%H:%M:%S")
                print(f"[{readable_time}] CPU: {update.cpu_percent:5.1f}% | RAM: {update.memory_percent:5.1f}%")
        except KeyboardInterrupt:
            print("\nStopped listening.")

if __name__ == "__main__":
    run()
