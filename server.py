import zmq
import re

# Nether pattern does full validation.
# Checks if string has two digits, a colon, and another two digits
PATTERN_24 = re.compile(r"^[\d]{2}:[\d]{2}$")
# Checks if string has one to two digits (but no leading 0), has a colon,
#       has two more digits 0-9, and an am/pm
PATTERN_12 = re.compile(r"^[1-9][\d]?:[\d]{2} ?(?:pm|am)$", re.IGNORECASE)
PATTERN_AM_PM = re.compile(r"pm", re.IGNORECASE)
PORT = 6701

def find_format(input_time):
    match_12 = PATTERN_12.fullmatch(input_time)
    match_24 = PATTERN_24.fullmatch(input_time) 
    if match_12:
        return "12"
    elif match_24:
        return "24"
    return None

# Assumes a valid 12-hour or 24-hour time
def extract_digits(input_time):
    colon_index = input_time.find(":")
    hours = int(input_time[0:colon_index])
    minutes = int(input_time[colon_index + 1 : colon_index + 2])
    return (hours, minutes)

def has_valid_hours_minutes(format, hours, minutes):
    if hours > 23 or minutes > 59 :
        return None
    if format == "24":
        return ("24", hours, minutes)
    if hours > 0 and hours < 13:
        return ("12", hours, minutes)
    return None

# Returns None for invalid times
def get_tuple_time(input_time):
    format = find_format(input_time)
    if format is None:
        return None

    hours, minutes = extract_digits(input_time)

    if not has_valid_hours_minutes(format, hours, minutes):
        return None

    if PATTERN_AM_PM.search(input_time) is not None:
        hours += 12
    return (format, hours, minutes)


def server_loop(socket):
    #  Wait for next request from client
    message = socket.recv()
    message = message.decode()
    print(f"Recieved message: {message}")

    tuple_time = get_tuple_time(message)

    response = f"{tuple_time}"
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
