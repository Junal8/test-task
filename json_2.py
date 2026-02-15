

import pandas as pd
import json
pd.set_option('display.max_colwidth', None)

url = "https://orcid.org/0000-0002-8520-7267/allWorks.json?sort=date&sortAsc=false"


# данные
data_set = pd.read_json(url)
items_normal = pd.json_normalize(data_set['groups'])
items_normal.head(1)

# найдем максимальное количество работ в одном списке
max_description = []


for i in range(len(items_normal['works'])):
    data = items_normal['works'][i]
     # Если data список, то нужно углубиться еще на уровень
    if isinstance(data, list):
        max_description.append(len(data))

max_desc = max(max_description)
max_desc

count_External = []
# создаем пустой датафрейм с необходимыми полями
general = pd.DataFrame(columns=['id', 'год', 'название', 'идентификатор', 'тип'])


# функция для обработки всех описаний на каждую работу
def all_spisok (sp_num):
    for i in range(len(items_normal['works'])):
        data = items_normal['works'][i]
        # Если data список, то нужно углубиться еще на уровень
        if isinstance(data, list):
            # проверка на ошибки
            try:
                actual_data = data[sp_num]
            except:
                continue
        else:
            actual_data = data[sp_num]

        # найдем сколько идентификаторов на каждую работу
        work_ids = actual_data['workExternalIdentifiers']
        count_External.append(len(work_ids))

        for k in range(max(count_External)):

    # проверка на ошибки
            try:
                putCode = actual_data['putCode']['value']
                publication_year = actual_data['publicationDate']['year']
                title = actual_data['title']['value']
                external_id = actual_data['workExternalIdentifiers'][k]['externalIdentifierId']['value']
                external_type = actual_data['workExternalIdentifiers'][k]['externalIdentifierType']['value']
            except:
                continue

            # полученные данные записываем в датафрейм
            general.loc[len(general)]= [putCode, publication_year, title, external_id, external_type]


for i in range (max_desc):
    all_spisok(i)

general.info()

general.head(3)

# проверим на полные дубли
general = general.drop_duplicates()
general.info()

general['тип'].value_counts()

# условие externalIdentifierType = doi или eid
general_table = general.query('тип in ["doi", "eid"]')

general_table.info()

general_table.head(3)

# год преобразуем в число
def floating(dt, col):
    dt[col] = dt[col].replace(',', '.', regex=True).astype(float)
    pd.options.display.float_format = '{:.0f}'.format
    dt[col] = dt[col].fillna(0)

for i in ['год']:
    floating(general_table, i)

general_table.to_excel(r'C:\Users\Junal\Desktop\Тестовое\Новая папка\itog.xlsx',
                 index=False)