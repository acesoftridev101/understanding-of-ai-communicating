
def neuralese_decode(data, max_layers=10):
    current = data

    for layer in range(max_layers):
        print(f"\n--- Layer {layer + 1} ---")
        print("Input:", current)

        try:
            # Convert comma-separated numbers into integers
            if isinstance(current, str):
                numbers = [
                    int(x.strip())
                    for x in current.split(",")
                ]
            else:
                numbers = current

            # Decode ASCII
            decoded = "".join(
                chr(n) for n in numbers
            )

            print("Decoded:", decoded)

            current = decoded

            # Stop if the result isn't another number sequence
            try:
                [int(x.strip()) for x in current.split(",")]
            except ValueError:
                break

        except (ValueError, TypeError):
            print("Cannot decode further.")
            break

    return current


# Example
encoded = input("NEURALESE INPUT: ")

result = neuralese_decode(encoded)

print("\nFINAL RESULT:")
print(result)
