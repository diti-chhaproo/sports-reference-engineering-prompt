import json

def load_data(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def build_matrix(data):
    teams = sorted(data.keys())
    
    header = "Tm".ljust(6) + "".join(team.ljust(5) for team in teams)
    print(header)
    print("-" * len(header))
    
    for team in teams:
        row = team.ljust(4)
        for opponent in teams:
            if team == opponent:
                cell = "--"
            else:
                record = data[team][opponent]
                cell = f"{record['W']}"
            row += cell.rjust(4)
        print(row)

def main():
    data = load_data('win_loss_data.json')
    build_matrix(data)

if __name__ == "__main__":
    main()