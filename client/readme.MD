use this for :
python -m grpc_tools.protoc -I./protos --python_out=./generated --grpc_python_out=./generated ./protos/service.proto


Things to add : 
1. Multi-server Monitoring Feature so one client watches multiple devices at once
2. Add desktop notifications or a log file when your PC's CPU/RAM spikes while gaming or training a model
3. Add more system vitals (like disk space, network upload/download speed, or battery percentage)
