def transform_data(data):

    print("Cleaning Data...")

    # Missing values
    data.ffill(inplace=True)

    # Remove duplicates
    data.drop_duplicates(inplace=True)

    # Convert date
    data['last_update'] = data['last_update'].astype(str)

    print("Data Cleaning Completed")

    return data