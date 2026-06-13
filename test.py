from src.pathfixer.pathfixer import fix_path

def main():
    input_url = "file:///home/user/Desktop/test%20file.txt"
    fixed_path = fix_path(input_url)
    print(f"Output: {fixed_path}")

if __name__ == "__main__":
    main()
