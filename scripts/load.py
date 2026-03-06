import psycopg2

def load_data(data):

    conn = psycopg2.connect(
    host="localhost",
    database="air_quality_db",
    user="postgres",
    password="admin"
)

    cursor = conn.cursor()

    for index,row in data.iterrows():

        cursor.execute("""

        INSERT INTO air_quality
        (country,state,city,station,last_update,latitude,longitude,
        pollutant_id,pollutant_min,pollutant_max,pollutant_avg)

        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)

        """,

        (
        row['country'],
        row['state'],
        row['city'],
        row['station'],
        row['last_update'],
        row['latitude'],
        row['longitude'],
        row['pollutant_id'],
        row['pollutant_min'],
        row['pollutant_max'],
        row['pollutant_avg']
        ))

    conn.commit()
    conn.close()

    print("Data Loaded Successfully")