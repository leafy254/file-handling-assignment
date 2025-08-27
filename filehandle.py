

def main():
    
    filename = input("Enter the name of the file to read: ")

    try:
        
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()

        
        modified_content = content.upper()

       
        with open("newfile.txt", "w", encoding="utf-8") as outfile:
            outfile.write("=== MODIFIED FILE ===\n\n")
            outfile.write(modified_content)

        print("✅ Success! A new file called 'newfile.txt' has been created.")

    except FileNotFoundError:
       
        print("❌ Error: The file you entered does not exist.")

    except PermissionError:
        
        print("❌ Error: You don't have permission to read this file.")

    except Exception as e:
        
        print(f"❌ An unexpected error occurred: {e}")



if __name__ == "__main__":
    main()
