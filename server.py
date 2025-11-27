import zmq
import re, datetime

# Checks if string has two digits, a colon, another two digits, and am/pm
#   Does NOT do validation, i.e. 99:99pm is a valid string.
PATTERN_12 = re.compile(r"^[\d]{2}:[\d]{2} ?(?:pm|am)$", re.IGNORECASE)
# Checks if string has two digits, a colon, and another two digits
#   Does NOT do validation, i.e. 99:99 is a valid string.
PATTERN_24 = re.compile(r"^[\d]{2}:[\d]{2}$")
PORT = 6701

def is_valid_time(input_time):
    match_12 = PATTERN_12.fullmatch(input_time)
    match_24 = PATTERN_24.fullmatch(input_time) 
    if (match_12 is not None 
            or match_24 is not None):
        return True
    return False

def server_loop(socket):
    #  Wait for next request from client
    message = socket.recv()
    message = message.decode()
    print(f"Recieved message: {message}")

    is_valid = is_valid_time(message)

    response = message.upper()
    response += f" {is_valid}"
    socket.send(response.encode())
    print(f"Sent response: {response}")
    print()

if __name__ == "__main__":
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind(f"tcp://*:{PORT}")
    print(f"Timezone conversion microservice running on port {PORT}.\n")

    try:
        while True:
            server_loop(socket)

    except KeyboardInterrupt:
        print("Goodbye!")

    finally:
        socket.close()
