import time
import grpc
import psutil
from concurrent import futures
import sys

sys.path.append("./generated")
import service_pb2
import service_pb2_grpc


class MonitorServicer(service_pb2_grpc.MonitorServiceServicer):
    def Ping(self, request, context):
        return service_pb2.PingResponse(status=f"Pong from {request.client_id}")

    def StreamMetrics(self, request, context):
        print("Client connected to live telemetry stream.")
        while context.is_active():
            cpu = psutil.cpu_percent(interval=request.interval_seconds)
            memory = psutil.virtual_memory().percent

            yield service_pb2.MetricUpdate(
                cpu_percent=cpu,
                memory_percent=memory,
                timestamp=int(time.time())
            )
        print("Client disconnected from stream.")


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_MonitorServiceServicer_to_server(MonitorServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("Live Telemetry gRPC Server running on port 50051...")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
