import grpc
import hello_pb2
import hello_pb2_grpc

def test_server_stream():
    channel = grpc.insecure_channel('localhost:9090')
    stub = hello_pb2_grpc.HelloServiceStub(channel)
    request = hello_pb2.HelloRequest(name="PAPABNDEV")
    responses = stub.SayHelloStream(request)
    print("Server streaming responses:")
    for response in responses:
        print(response.message)

if __name__ == "__main__":
    test_server_stream()