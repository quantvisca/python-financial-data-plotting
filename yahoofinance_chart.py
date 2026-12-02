# as i said in the README FILE, this code is updated in the notebook with the same name as this file.

# THIS IS A FIRST VERSION OF MY MOST RECENT NOTEBOOKS

#-----END---IMPORT---SECTION---------------------------------------------------

import matplotlib.pyplot as plt
import numpy as np 
import yfinance as yf

#-----END---IMPORT---SECTION---------------------------------------------------

#--------DATA---DOWNLOAD-------------------------------------------------------

ticker = input("Input the ticker...")
data_down = yf.download(ticker, period="1y",
                        interval= "1d",
                        multi_level_index=False)

#---------DATA---DOWNLOAD---END------------------------------------------------

#---------YEARLY---SHARPE---RATIO----------------------------------------------

#let's use an hypotetical risk free ratio, the expected Sratios will resul
rf_percent = 0.00  

rp = data_down["Close"].pct_change().dropna() 
#pct_change calculates percentual variation everyday between the current and the  day before.

rp_mean = rp.mean()
#Reduces the output to one single number, this is useful for the yearly sharpe ratio

#A yearly sharpe ratio is calculated multiplying the square root of market-open days (252)
#note: the bitcoin market is opened 365 days every year

rp_std = rp.std(ddof=1) #ddof is the parameter for Delta Degrees of Freedom
#adding ddof=1 we strip one degree of freedom, correcting the divident from N to N-1.
#This makes the sharpe ratio lower overall, compensating for the hypotetical Rf of 0

#dividing by N-1, we will get an higher standard deviation,

#even if the effect are not linked (must not be taken as advice), 
sharpe_std_year = (rp_mean / rp_std) * np.sqrt(252)
print(sharpe_std_year)



#--------END---SHARPE---BLOCK--------------------------------------------------

#--------START--MATPLOTLIB-----------------------------------------------------

#========================================
#=Sharpe ratio (static/rolling) plotting=
#========================================

plt.style.use("dark_background") #setting up a black background

plt.axhline(    #instead of a normal plot we draw a x=0 line, then give the y
    sharpe_std_year,
    color="white",
    linestyle="--",
    alpha=0.6,
    label=f"Static Sharpe ratio, Rf={rf_percent}"
)

plt.title("Rolling and Yearly (simulated Rf rate of 0.00) Sharpe ratios compared",
           family="arial")
plt.xlabel("Time", family="arial")
plt.ylabel(f"Sharpe ratio (adimensional) for {ticker}", family="arial")
plt.legend()
plt.figure()




#=======================
#===OCHL data plotting==   #the data in the first 4 columns will be seen here
#=======================

plt.style.use("dark_background") #setting a black background

print(data_down)

plt.plot(data_down["Close"],
         color="lightblue",
         label="Closes at",
         linewidth=1,
         linestyle="dotted")

plt.plot(data_down["High"],
         color="green",
         label="Highs")

plt.plot(data_down["Low"],
         color="red",
         label="Lows")

plt.plot(data_down["Open"],
         color="white",
         label="Opened at",
         linestyle="dashed",
         linewidth=1)

plt.grid(axis="both",
         linestyle="dotted",
         color="lightgray")


plt.title(f"1 year of {ticker}, 1d timeframe, yahoo finance", family="arial")
plt.xlabel('Time')
plt.ylabel('Price (USD)', family="arial", size=10)
plt.legend()
plt.figure() #crete another figure with this function

#=========================
#=Trading volume plotting=
#=========================

plt.title(f"Total Trading Volume in USD of {ticker}, in the 1d timeframe for 1y")
plt.xlabel("Time")
plt.ylabel("Trading volume in USD ( V * 10^8 )")
plt.grid(axis="both",
         linestyle="dotted",
         color="lightgray")
plt.style.use("dark_background")
plt.plot(data_down["Volume"])
plt.show()

#------------------------------------------------------------------------------
