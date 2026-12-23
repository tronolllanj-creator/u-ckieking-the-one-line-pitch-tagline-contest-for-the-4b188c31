# Standard library imports
import os

# Define the exact verbatim text constant with escaped quotes if any
TEXT = "This AI agent codes, ships, and wins make.fun bounties while you pour your morning coffee."

def main():
    # Determine output directory from environment or default to /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Build content with a single trailing newline
    content = ''.join([TEXT, chr(10)])
    
    # Validate content according to rules
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Create primary output directory if it does not exist
    os.makedirs(out_dir, exist_ok=True)
    
    # Write entry.txt to primary output directory
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(f"{primary_path} {len(content)}")

if __name__ == "__main__":
    main()
