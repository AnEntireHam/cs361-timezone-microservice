import zmq

PORT = 6701
context = zmq.Context()

def print_response(message):
    print(f"Sending message: {message}")
    socket.send(message.encode())
    response = socket.recv().decode()
    print(f"Received response: {response}")
    print()

if __name__ == "__main__":
    socket = context.socket(zmq.REQ)
    socket.connect(f"tcp://localhost:{PORT}")
    print(f"Timezone client running on port {PORT}.")
    print()

    message = "Hello there!"
    print_response(message)

    message = "2:00 pm"
    print_response(message)

    message = "2:00am"
    print_response(message)

    message = "2:00PM"
    print_response(message)

    message = "02:00pm"
    print_response(message)

    message = "2:00"
    print_response(message)

    message = "23:59 pm"
    print_response(message)

    message = "23:59"
    print_response(message)

    message = "00:50"
    print_response(message)

    message = "00:50 pm"
    print_response(message)

    message = "13:00pm"
    print_response(message)
