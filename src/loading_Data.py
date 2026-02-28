import pandas as pd


df1 = pd.read_csv('../data/data_1.csv')

input_features = [
    'p1_health', 'p1_x_coord', 'p1_y_coord', 'p1_is_jumping', 'p1_is_crouching', 'p1_is_player_in_move',
    'p2_health', 'p2_x_coord', 'p2_y_coord', 'p2_is_jumping', 'p2_is_crouching', 'p2_is_player_in_move', 
    'p2_timer'
]

X = df1[input_features]


from sklearn.preprocessing import StandardScaler
scaler_p1_health = StandardScaler()
scaler_p1_health.fit(X[['p1_health']])

scaler_p1_x_coord = StandardScaler()
scaler_p1_x_coord.fit(X[['p1_x_coord']])

scaler_p1_y_coord = StandardScaler()
scaler_p1_y_coord.fit(X[['p1_y_coord']])

scaler_p2_health = StandardScaler()
scaler_p2_health.fit(X[['p2_health']])

scaler_p2_x_coord = StandardScaler()
scaler_p2_x_coord.fit(X[['p2_x_coord']])

scaler_p2_y_coord = StandardScaler()
scaler_p2_y_coord.fit(X[['p2_y_coord']])

scaler_p2_timer = StandardScaler()
scaler_p2_timer.fit(X[['p2_timer']])

from joblib import load
# Load the model
model_up = load('../models/p2_up.joblib')
model_B = load('../models/p2_B.joblib')
model_down = load('../models/p2_down.joblib')
model_left = load('../models/p2_left.joblib')
model_R = load('../models/p2_R.joblib')
model_right = load('../models/p2_right.joblib')
model_y = load('../models/p2_Y.joblib')






for i, row in X.iterrows():
    lis = []
    in_df = pd.DataFrame([row[input_features]], columns=input_features)



    in_df['p1_health'] = scaler_p1_health.transform(in_df[['p1_health']])[0][0]
    in_df['p1_x_coord'] =scaler_p1_x_coord.transform(in_df[['p1_x_coord']])[0][0]
    in_df['p1_y_coord'] = scaler_p1_y_coord.transform(in_df[['p1_y_coord']])[0][0]
    in_df['p1_is_jumping'] = int(in_df['p1_is_jumping'])         
    in_df['p1_is_crouching'] = int(in_df['p1_is_crouching'])
    in_df['p1_is_player_in_move'] = int(in_df['p1_is_player_in_move'])

           
    in_df['p1_health'] = scaler_p2_health.transform(in_df[['p2_health']])[0][0]
    in_df['p1_x_coord'] = scaler_p2_x_coord.transform(in_df[['p2_x_coord']])[0][0]
    in_df['p1_y_coord'] = scaler_p2_y_coord.transform(in_df[['p2_y_coord']])[0][0]
    in_df['p1_is_jumping'] =int(in_df['p2_is_jumping'])
    in_df['p1_is_crouching'] =int(in_df['p2_is_crouching'])
    in_df['p1_is_player_in_move'] =int(in_df['p2_is_player_in_move'])

    in_df['p2_timer'] = scaler_p2_timer.transform(in_df[['p2_timer']])[0][0]



    

    # Convert to True/False
    lis.append(bool(model_up.predict(in_df)[0] ))
    lis.append(bool(model_down.predict(in_df)[0] ))
    lis.append(bool(model_right.predict(in_df)[0] ))
    lis.append(bool(model_left.predict(in_df)[0] ))
    lis.append(bool(model_y.predict(in_df)[0] ))
    lis.append(bool(model_B.predict(in_df)[0] ))
    lis.append(bool(model_R.predict(in_df)[0] ))

    import csv
    
    file_path = '../data/output1.csv'
    # Writing a single list in append mode
    with open(file_path, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(lis)
    

    

    # break  # remove when you want to run on full dataset
