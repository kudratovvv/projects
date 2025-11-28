import json

with open('films.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

result = []
max_rating = -1
best_film = None
longestName = 10
new_result = []


for edge in data['data']['aggregations']['edges']:
    film = edge['node']
    name = film.get('name', 'none')

    if film.get('ratings'):
        rating = film['ratings'][0].get('value')

        result.append({'name': name, 'ratings':rating})

# for film in result:
#     if film.get('ratings') is not None and film['ratings'] > max_rating:
#         max_rating = film['ratings']
#         best_film = film

print(result)
for film in result:
    if len(film['name']) < longestName:
        longest_name = film['name']
        new_result.append({'name': [name], 'ratings': film['ratings']})


print(best_film)
print(new_result)



# with open('films_with_ratings.json', 'w', encoding='utf-8') as file:
#     json.dump(result, file, ensure_ascii=False, indent=4)

# print('\n'.join(result))
