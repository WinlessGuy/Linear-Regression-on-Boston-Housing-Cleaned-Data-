import sklearn
import pandas as pd
import  seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats  import boxcox, yeojohnson,zscore
from scipy.stats.mstats import winsorize
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder


def ouliers_Detector(ser): # I will be providing the pd Series hence called it ser
    Q1 = ser.quantile(0.25)
    Q3 = ser.quantile(0.75)
    IQR = Q3 - Q1
    lower_bound  = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    #outleirs = 





def main():
    df = pd.read_csv("D:\\Machine learning\\The course\\Sklearn Intro\\housing.data",header = None, delim_whitespace = True)
    #print(df.head(2))
    cols = ['CRIM','ZN','INDUS','CHAS','NOX','RM','AGE','DIS','RAD','TAX','PTRATIO','B','LSTAT','MEDV']
    df.columns= cols

    #print(df.head(5))

    # handling the duplicates mate
    #print(df.duplicated().sum())
    df.drop_duplicates(keep = 'first')
    #print(df.duplicated().sum())
    
    
    
    # Checking for the outliers in all of the columns
    import matplotlib.pyplot as plt
    import seaborn as sns



    # Fixing the outliers of CRIM
    """
    sns.boxplot(x = df["CRIM"])
    plt.title("THe box plot of CRIM")
    plt.show()
    """
    Q1_CRIM  = df["CRIM"].quantile(0.25)
    Q3_CRIM = df["CRIM"].quantile(0.75)
    IQR_CRIM = Q3_CRIM - Q1_CRIM
    lower_bound_CRIM = Q1_CRIM - 1.5 * IQR_CRIM
    upper_bound_CRIM = Q3_CRIM +1.5 * IQR_CRIM
    outleirs_CRIM = df[(df["CRIM"] < lower_bound_CRIM) | (df["CRIM"] > upper_bound_CRIM)]
    num_outl_CRIM = len(outleirs_CRIM)
    #print(f"The total number of outleirs in CRIM are {num_outl_CRIM} ")

    # Fixing the outliers via winsorization
    from scipy.stats.mstats import winsorize
    # 14 percent winsorization on the Right
    df["CRIM"] = pd.Series(winsorize(df["CRIM"], limits= (0,0.14)))
    #Checking the outliers again 
    print("Checking the outliers again for CRIM")
    Q1_CRIM_n  = df["CRIM"].quantile(0.25)
    Q3_CRIM_n = df["CRIM"].quantile(0.75)
    IQR_CRIM_n = Q3_CRIM_n - Q1_CRIM_n
    lower_bound_CRIM_n = Q1_CRIM_n - 1.5 * IQR_CRIM_n
    upper_bound_CRIM_n = Q3_CRIM_n +1.5 * IQR_CRIM_n
    outleirs_CRIM_n = df[(df["CRIM"] < lower_bound_CRIM_n) | (df["CRIM"] > upper_bound_CRIM_n)]
    num_outl_CRIM_n = len(outleirs_CRIM_n)
    #print(f"The total number of outleirs in CRIM are {num_outl_CRIM_n} ")
    # Making the box plot again
    """
    sns.boxplot(x = df["CRIM"])
    plt.title("Box plot after handling the outliers")
    plt.show()
    """
    # Outliers have been handled
    


    # Now handling the outliers of ZN
   # sns.boxplot(x = df["ZN"])
   # plt.title("Box plot of ZN")
   # plt.show()
    # IQR method for detection
    Q1_ZN = df["ZN"].quantile(0.25)
    Q3_ZN = df["ZN"].quantile(0.75)
    IQR_ZN = Q3_ZN - Q1_ZN
    lower_bound_ZN = Q1_ZN - 1.5 * IQR_ZN
    upper_bound_ZN = Q3_ZN + 1.5 * IQR_ZN
    outliers_ZN = df[(df["ZN"] < lower_bound_ZN)  | (df["ZN"] > upper_bound_ZN)]
    num_de_outl_zn = len(outliers_ZN)
    print(f"The outliers in ZN are {num_de_outl_zn}")
    # Winsorize for 14 % 
    df["ZN"] = pd.Series(winsorize(df["ZN"], limits = (0,0.14)))
    #Now checking for the outliers again
    Q1_ZN_n = df["ZN"].quantile(0.25)
    Q3_ZN_n = df["ZN"].quantile(0.75)
    IQR_ZN_n = Q3_ZN_n - Q1_ZN_n
    lower_bound_ZN_n = Q1_ZN_n - 1.5 * IQR_ZN_n
    upper_bound_ZN_n = Q3_ZN_n + 1.5 * IQR_ZN_n
    outliers_ZN_n = df[(df["ZN"] < lower_bound_ZN_n)  | (df["ZN"] > upper_bound_ZN_n)]
    num_de_outl_zn_n = len(outliers_ZN_n)
   # print(f"The outliers in ZN are {num_de_outl_zn_n}")
   # sns.boxplot(df["ZN"])
   # plt.title("Checking outliers again in ZN")
   # plt.show()



   # Handling the outliers for CHAS
   # IQR for checking the outliers
    Q1_CHAS = df["CHAS"].quantile(0.25) 
    Q3_CHAS= df["CHAS"].quantile(0.75)
    IQR_CHAS = Q3_CHAS - Q1_CHAS
    lower_bound_CHAS = Q1_CHAS - 1.5 * IQR_CHAS
    upper_bound_CHAS = Q3_CHAS + 1.5 * IQR_CHAS
    outliers_CHAS = len(df[(df["CHAS"] < lower_bound_CHAS) | (df["CHAS"] > upper_bound_CHAS)])
    #print(f"The outliers in CHAS {outliers_CHAS}")
    #Handling the outliers
    df["CHAS"] = pd.Series(winsorize(df["CHAS"] , limits = (0,0.08)))
    Q1_CHAS_n = df["CHAS"].quantile(0.25) 
    Q3_CHAS_n = df["CHAS"].quantile(0.75)
    IQR_CHAS_n = Q3_CHAS_n - Q1_CHAS_n
    lower_bound_CHAS_n = Q1_CHAS_n - 1.5 * IQR_CHAS_n
    upper_bound_CHAS_n = Q3_CHAS_n + 1.5 * IQR_CHAS_n
    outliers_CHAS_n = len(df[(df["CHAS"] < lower_bound_CHAS_n) | (df["CHAS"] > upper_bound_CHAS_n)])
    #print(f"The outliers in CHAS {outliers_CHAS_n}")



    #Handling the outliers of RM
    Q1_RM = df["RM"].quantile(0.25)
    Q3_RM = df["RM"].quantile(0.75)
    IQR_RM = Q3_RM - Q1_RM
    lower_bound_RM = Q1_RM - 1.5 * IQR_RM
    upper_bound_RM = Q3_RM + 1.5 * IQR_RM
    outleirs_RM = len(df[(df["RM"] < lower_bound_RM) | (df["RM"] > upper_bound_RM)])
    #print(f"The outliers in RM are {outleirs_RM}")
    # Winsorize at 0.06
    df["RM"] = pd.Series(winsorize(df["RM"] , limits = (0.08,0.08)))
    Q1_RM_n = df["RM"].quantile(0.25)
    Q3_RM_n = df["RM"].quantile(0.75)
    IQR_RM_n = Q3_RM_n - Q1_RM_n
    lower_bound_RM_n = Q1_RM_n - 1.5 * IQR_RM_n
    upper_bound_RM_n = Q3_RM_n + 1.5 * IQR_RM_n
    outleirs_RM_n = len(df[(df["RM"] < lower_bound_RM_n) | (df["RM"] > upper_bound_RM_n)])
    #print(f"The outliers in RM are {outleirs_RM_n}")



    # Fixing the outliers of DIS
    #IQR method for DIS
    Q1_DIS = df["DIS"].quantile(0.25)
    Q3_DIS = df["DIS"].quantile(0.75)
    IQR_DIS = Q3_DIS - Q1_DIS
    lower_bound_DIS = Q1_DIS - 1.5 * IQR_DIS
    upper_bound_DIS = Q3_DIS + 1.5 * IQR_DIS
    outliers_DIS = len( df[(df["DIS"] < lower_bound_DIS) | (df["DIS"] > upper_bound_DIS)])
    #print(f"The number of outliers in DIS {outliers_DIS}")
    #Now fixing through winsorization
    df["DIS"] = pd.Series(winsorize(df["DIS"] , limits = (0.0099,0.0099)) )
    #Checking outliers again
    Q1_DIS_n = df["DIS"].quantile(0.25)
    Q3_DIS_n = df["DIS"].quantile(0.75)
    IQR_DIS_n = Q3_DIS_n - Q1_DIS_n
    lower_bound_DIS_n = Q1_DIS_n - 1.5 * IQR_DIS_n
    upper_bound_DIS_n = Q3_DIS_n + 1.5 * IQR_DIS_n
    outliers_DIS_n = len( df[(df["DIS"] < lower_bound_DIS_n) | (df["DIS"] > upper_bound_DIS_n)])
    #print(f"The number of outliers in DIS {outliers_DIS_n}")



    # Fixing outliers of PTRATIO
    Q1_PTRATIO = df["PTRATIO"].quantile(0.25)
    Q3_PTRATIO = df["PTRATIO"].quantile(0.75)
    IQR_PTRATIO = Q3_PTRATIO - Q1_PTRATIO
    lower_bound_PTRATIO =  Q1_PTRATIO - 1.5 * IQR_PTRATIO
    upper_bound_PTRATIO = Q3_PTRATIO + 1. * IQR_PTRATIO
    outliers_PTRAIO = len(df[(df["PTRATIO"] < lower_bound_PTRATIO) | (df["PTRATIO"] > upper_bound_PTRATIO)])
    print(f"The number of outliers in PTRATIO are {outliers_PTRAIO}")
    #sns.boxplot(x = df["PTRATIO"])
    #plt.title("Box plot of PTRATIO ")
    #plt.show()
    # winsorize
    df["PTRATIO"] = pd.Series(winsorize(df["PTRATIO"] , limits = (0.03, 0)))
    Q1_PTRATIO_n = df["PTRATIO"].quantile(0.25)
    Q3_PTRATIO_n = df["PTRATIO"].quantile(0.75)
    IQR_PTRATIO_n = Q3_PTRATIO_n - Q1_PTRATIO_n
    lower_bound_PTRATIO_n =  Q1_PTRATIO_n - 1.5 * IQR_PTRATIO_n
    upper_bound_PTRATIO_n = Q3_PTRATIO_n + 1. * IQR_PTRATIO_n
    outliers_PTRAIO_n = len(df[(df["PTRATIO"] < lower_bound_PTRATIO_n) | (df["PTRATIO"] > upper_bound_PTRATIO_n)])
    #print(f"The number of outliers in PTRATIO are {outliers_PTRAIO_n}")
    #sns.boxplot(x = df["PTRATIO"])
    #plt.title("Box plot of PTRATIO ")
    #plt.show()



    # Now fixing the outliers of B
    Q1_B = df["B"].quantile(0.25)
    Q3_B = df["B"].quantile(0.75)
    IQR_B = Q3_B- Q1_B
    lower_bound_B = Q1_B - 1.5 * IQR_B
    upper_bound_B = Q3_B + 1.5 * IQR_B
    outliers_B = len(df[(df["B"] < lower_bound_B) | (df["B"] > upper_bound_B)])
    #print(f"The number of outliers in B Are {outliers_B}")
    #sns.boxplot(x = df["B"])
    #plt.title("B jo boxplot")
    #plt.show()
    # Winsorize of 0.16
    df["B"] = pd.Series(winsorize(df["B"] , limits = (0.16,0)))
    Q1_B_n = df["B"].quantile(0.25)
    Q3_B_n = df["B"].quantile(0.75)
    IQR_B_n = Q3_B_n - Q1_B_n
    lower_bound_B_n = Q1_B_n - 1.5 * IQR_B_n
    upper_bound_B_n = Q3_B_n + 1.5 * IQR_B_n
    outliers_B_n = len(df[(df["B"] < lower_bound_B_n) | (df["B"] > upper_bound_B_n)])
    #print(f"The number of outliers in B Are {outliers_B_n}")
    #sns.boxplot(x = df["B"])
    #plt.title("B jo boxplot")
    #plt.show()



    # Now fixing the outliers of LSTAT
    Q1_LSTAT = df["LSTAT"].quantile(0.25)
    Q3_LSTAT = df["LSTAT"].quantile(0.75)
    IQR_LSTAT = Q3_LSTAT - Q1_LSTAT
    lower_bound_LSTAT = Q1_LSTAT - 1.5 * IQR_LSTAT
    upper_bound_LSTAT = Q3_LSTAT + 1.5 * IQR_LSTAT
    outliers_LSTAT = len(df[(df["LSTAT"] < lower_bound_LSTAT) | (df["LSTAT"] > upper_bound_LSTAT)])
    #print(f'The outliers of LSTAT are {outliers_LSTAT}')
    #sns.boxplot(x = df["LSTAT"])
    #plt.title("LSTAT jo boxplot")
    #plt.show()
    df["LSTAT"] = pd.Series(winsorize(df["LSTAT"] , limits = (0,0.16)))
    Q1_LSTAT_n = df["LSTAT"].quantile(0.25)
    Q3_LSTAT_n = df["LSTAT"].quantile(0.75)
    IQR_LSTAT_n = Q3_LSTAT_n - Q1_LSTAT_n
    lower_bound_LSTAT_n = Q1_LSTAT_n - 1.5 * IQR_LSTAT_n
    upper_bound_LSTAT_n = Q3_LSTAT_n + 1.5 * IQR_LSTAT_n
    outliers_LSTAT_n = len(df[(df["LSTAT"] < lower_bound_LSTAT_n) | (df["LSTAT"] > upper_bound_LSTAT_n)])
    #print(f'The outliers of LSTAT are {outliers_LSTAT_n}')
    #sns.boxplot(x = df["LSTAT"])
    #plt.title("LSTAT jo boxplot")
    #plt.show()



    # Handling the outleirs of MEDV
    Q1_MEDV = df["MEDV"].quantile(0.25)
    Q3_MEDV = df["MEDV"].quantile(0.75)
    IQR_MEDV = Q3_MEDV - Q1_MEDV
    lower_bound_MEDV = Q1_MEDV - 1.5 * IQR_MEDV
    upper_bound_MEDV = Q3_MEDV + 1.5 * IQR_MEDV
    outliers_MEDV = len(df[(df["MEDV"] < lower_bound_MEDV) | (df["MEDV"] > upper_bound_MEDV)])
    #print(f"The number of outliers in MEDV are {outliers_MEDV}")
    #sns.boxplot(x = df["MEDV"])
    #plt.title("MEDV jo boxplot")
    #plt.show()
    df["MEDV"]  = pd.Series(winsorize(df["MEDV"] , limits = (0.009 , 0.08)))
    Q1_MEDV_n = df["MEDV"].quantile(0.25)
    Q3_MEDV_n = df["MEDV"].quantile(0.75)
    IQR_MEDV_n = Q3_MEDV_n - Q1_MEDV_n
    lower_bound_MEDV_n = Q1_MEDV_n - 1.5 * IQR_MEDV_n
    upper_bound_MEDV_n = Q3_MEDV_n + 1.5 * IQR_MEDV_n
    outliers_MEDV_n = len(df[(df["MEDV"] < lower_bound_MEDV_n) | (df["MEDV"] > upper_bound_MEDV_n)])
    #print(f"The number of outliers in MEDV are {outliers_MEDV_n}")
    #sns.boxplot(x = df["MEDV"])
    #plt.title("MEDV jo boxplot")
    #plt.show()



    # Skewness of CRIM
    #sns.boxplot(x = df["CRIM"])
    #plt.title("Box plots after handling the outliers de CRIM")
    #plt.show()
    skew_CRIM = df["CRIM"].skew()
    #print(f"The skew of CRIM {skew_CRIM}")
    min_CRIM = np.min(df["CRIM"])
    #print(f"The min value of CRIM {min_CRIM}")
    # Right skewed aahay
    from scipy.stats import boxcox
    df["CRIM"] = boxcox(df["CRIM"] , lmbda = -0.1)
    new_skew_CRIM = df["CRIM"].skew()
    #print(f"THe new skew value {new_skew_CRIM}")
    #sns.boxplot(x = df["CRIM"])
    #plt.title("Box plots after handling the outliers de CRIM")
    #plt.show()



    # Now handlign the skewness of ZN
    skew_ZN = df["ZN"].skew()
    #print(f"The skewness of zn {skew_ZN}")
    #sns.boxplot(x = df["ZN"])
    #plt.title("ZN")
    #plt.show()
    min_ZN = np.min(df["ZN"])
    #print(f'The minimum value {min_ZN}')
    # WE have to use the yeo johnson on this one
    from scipy.stats import yeojohnson
    df["ZN"],lmbda = yeojohnson(df["ZN"])
    df.drop_duplicates(keep= 'first',inplace = True)
    df["ZN"] = np.cbrt(df["ZN"])
    new_skew_ZN = df["ZN"].skew()    
    #print(f"New skew values {new_skew_ZN}")
    # Bro the skew vlaue just wont go below 1.069 wtf???
   



    # handling the skew value of the next fucking column
    skew_INDUS = df["INDUS"].skew()
    #print(f'Skew value of indus {skew_INDUS}')
    #print(np.min(df["INDUS"])) 0.46
    from scipy.stats import boxcox
    df["INDUS"] = boxcox(df["INDUS"], lmbda = 0.5)
    #print(f"THe new skew value {df["INDUS"].skew()}")

    # handling the skew of  CHAS
    skew_CHAS = df["CHAS"].skew()
    #print(f"THe skew of CHAS {skew_CHAS}")
    #print(np.min(df["CHAS"]))
    # No need to handle its skewness mate

    #Handling the skew of NOX
    skew_NOX = df["NOX"].skew()
    #print(f"Skew of NOX {skew_NOX}")
    from scipy.stats import boxcox
    df["NOX"] = boxcox(df["NOX"], lmbda = -0.95)
    new_skew_NOX = df["NOX"].skew()
    #print(f'New skew of NOX {new_skew_NOX}')

    # Handling teh skewness of RM
    skew_RM = df["RM"].skew()
    #print(f"SKew of RM {skew_RM} ")
    df["RM"] = boxcox(df["RM"], lmbda = -0.85)
    new_skew_RM = df["RM"].skew()
   # print(f"New skew of RM {new_skew_RM}")




    # Hndling skew of AGE
    skew_AGE = df["AGE"].skew()
    #print(f"THe skew of AGE {skew_AGE}")
    df["AGE"] = boxcox(df["AGE"], lmbda = 2.5)
    #print(f"The new skew of AGE {df["AGE"].skew()}")

    # Skew of DIS
    skew_DIS = df["DIS"].skew()
    #print(f"The skew of DIS {skew_DIS}")
    df["DIS"] = boxcox(df["DIS"] , lmbda = -0.25)
    #print(f"The new skew of DIS {df["DIS"].skew()}")

    # Skew of RAD
    skew_RAD = df["RAD"].skew()
    #print(f"The skew of RAD {skew_RAD} and min {np.min(df["RAD"])}")
    df["RAD"] = boxcox(df["RAD"], lmbda = -0.15)
    #print(f"The new skew value {df["RAD"].skew()}")

    #Skew of TAX
    skew_TAX = df["TAX"].skew()
    #print(f"The skew of TAX {skew_TAX} ")
    df["TAX"] = boxcox(df["TAX"], lmbda = -0.57)
    #print(f"The new skew of TAX {df["TAX"].skew()}")

    #Skew of PTRATIO
    skew_PTRATIO = df["PTRATIO"].skew()
    #print(f"The skew of PTRATIO {skew_PTRATIO}")
    df["PTRATIO"] = boxcox(df["PTRATIO"] , lmbda = 5.5) 
    #print(f"The new skew value is {df["PTRATIO"].skew()}")

    #skew of B
    skew_B = df["B"].skew()
    #print(f"The skew value of B is {skew_B}")
    df["B"],lmbda = boxcox(df["B"]  )
    #print(f"The new skew of B {df["B"].skew()}")

    
    
    
    #Skewness of LSTAT
    skew_LSTAT = df["LSTAT"].skew()
    #print(f"The skewness value of LSTAT is {skew_LSTAT} and the minimum value is {np.min(df["LSTAT"])}")
    # the skew value is already 0.054, there is no need to fix the skewness

    
    
    
    #Skewness of MEDV
    skew_MEDV = df["MEDV"].skew()
    #print(f"The skew value of MEDV {skew_MEDV}")
    df["MEDV"] = boxcox(df["MEDV"] , lmbda = 0.6)
    new_skew_MEDV = df["MEDV"].skew()
    #print(f"The new skew is {new_skew_MEDV}")

    
    #splitting the data frame into x and y
    x = df[["INDUS" ,"AGE" ,"PTRATIO" , "B" , "LSTAT"]]
    y = df["MEDV"]
    
    # now scaling all of the features on the standard scaler
    from sklearn.model_selection import train_test_split
    x_train,x_test,y_train,y_test = train_test_split(x,y, test_size= 0.25 , random_state= 42)
   
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    scaler.fit(x_train)
    # Scaler returns a numpy array
    x_tr_scaled = scaler.transform(x_train)
    x_ts_scaled = scaler.transform(x_test)
    x_tr_sc_df = pd.DataFrame(x_tr_scaled , columns = ["INDUS" ,"AGE" ,"PTRATIO" , "B" , "LSTAT"] , index = x_train.index)
    x_ts_sc_df = pd.DataFrame(x_ts_scaled , columns = ["INDUS" ,"AGE" ,"PTRATIO" , "B" , "LSTAT"] , index = x_test.index)
    print(f"The training data set \n {x_tr_sc_df}")

    """
    #Now checking teh feature correlation
    #relations = df.corr(method = 'pearson')
    #plt.figure(figsize= (16,8))
    #sns.heatmap(relations , annot= True , cmap = 'coolwarm' , fmt = '.2f' , linewidths= 0.2)
    #plt.title("The heatmap")
    #plt.show()

    # now using the wrapper methods to see which of the features are more important
    #Applying the forward selection
    from sklearn.feature_selection import SequentialFeatureSelector
    from sklearn.linear_model import LinearRegression
    model = LinearRegression()

    sfs = SequentialFeatureSelector(estimator= model , n_features_to_select= 8 , direction = 'forward')
    sfs.fit(x,y)
    forward_outputs = sfs.get_support()
    print(f"These are the outputs of forward selection \n{forward_outputs}")

    from sklearn.feature_selection import SequentialFeatureSelector 
    from sklearn.linear_model import LinearRegression
    model2 = LinearRegression()
    sfs2 = SequentialFeatureSelector(estimator= model2, n_features_to_select= 8 , direction = 'backward')
    sfs2.fit(x,y)
    backward_outputs = sfs2.get_support()
    print(f"THese are the outputs of the backward selection  \n{backward_outputs}")


    from sklearn.feature_selection import RFE
    rfe = RFE(estimator = model2, n_features_to_select= 8)
    rfe.fit(x,y)
    rfe_outputs = rfe.get_support()
    print(f"These are the outputs of the RFE \n{rfe_outputs}")

    # now using the LASSO to find out the best features 
    from sklearn.linear_model import Lasso
    lso = Lasso(alpha = 0.1)
    lso.fit(x,y)
    outputs_LASSO = lso.coef_
    print(f"These are the outptus of LASSO \n {outputs_LASSO}")

    from sklearn.linear_model import ElasticNet
    en = ElasticNet(alpha = 0.1 , l1_ratio= 0.5)
    en.fit(x,y)
    outputs_EN = en.coef_
    print(f"These are the outputs of EN \n {outputs_EN}")
    """
    print(x.shape)

    
    
    
    
    
    # Now working on the Linear Regression
    # Using the scatter plot for checking whether the features are linearly working with the target
    plt.figure(figsize= (6,6))
    sns.scatterplot(x = df["LSTAT"] , y = df["MEDV"])
    plt.title("LSTAT vs MEDV")
    plt.xlabel("LSTAT")
    plt.ylabel("MEDV")
    plt.show()

    sns.regplot(x = df["LSTAT"] , y = df["MEDV"], line_kws= {'color':'red'})
    plt.title("REG plot of LSTAT and MEDV")
    plt.xlabel("LSTAT")
    plt.ylabel("MEDV")
    plt.show()

main()