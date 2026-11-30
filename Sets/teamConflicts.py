
team_a = set(input().split())
team_b = set(input().split())

if team_a.intersection(team_b):
    print("Teams have common players.")
else:
    print("Teams do not have common players.")


