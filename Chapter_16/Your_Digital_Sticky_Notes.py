
# A good comment explains why we're doing something.
# This loop handles a known server bug that returns an empty list sometimes.
# It tries the request up to 3 times before giving up.
for attempt in range(3):
    try:
        data = get_data_from_server()
        break
    except Exception as e:
        print(f"Attempt {attempt + 1} failed. Retrying...")


