from agent import agent

def main():
    while True:
        query = input("Ask: ")
        try:
            response = agent(query)
            print("\n--- Agent Output ---")
            print(response)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
