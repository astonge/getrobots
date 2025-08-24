import requests
import argparse
import validators

class Robots:
    def get(self, url, allowed=False):
        r_txt = requests.get(url+'/robots.txt')
        r_txt_lines = r_txt.text.split('\n')
        for line in r_txt_lines:
            if not allowed:
                if 'Allow' in line:
                    print(line)
            else:
                if 'Allow' not in line:
                    print(line)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-d","--disallow", help="Show disallowed entries",action="store_true")
    parser.add_argument("-u","--url", help="The URL to connect to")
    args = parser.parse_args()
    
    if (validators.url(args.url)):
        r = Robots()
        r.get(args.url, args.disallow)
    else:
        print("Error - Please provide a valid URL.")

if __name__ == "__main__":
    main()
