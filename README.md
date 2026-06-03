Date: April 1, 2026

Name and Purpose
This is called GoodLuck Trading Agent. 
It allows a simple agent to make actions including buying stock, selling stock, and holding stock by training over a set number of iterations which are reinforced via basic reward.

Algorithms Used
The original thought was to keep this simple and build using a Deep Q-Network algo. It sounds like this approach does well with simple actions (like buy, sell, hold), when dealing with one asset type, and for working with early prototypes like we will here.
Ultimately, I decided against and went with the Proximal Policy Optimzation (PPO) approach instead. The primary rational here is that I might want to build on the prototype after the class, but also this RL method seems to do better in environments with a lot of noise (like trading markets), it provides stability in training, and it can make sense of risk strategies I may want to add later.

Dataset Information
The assignment did not require an external dataset so I am using a function which returns a NumPy array of 500 items. Each item being a price. The price item is generated using the NumPy sin() function and scaled up with a discrete value of 20. The prices also get shifted up to simulate a stock oscillator right around the $100 mark. Given the data is generated on the fly, this is the only pre-processing we really need to perform.

Libraries, Toolkits, and Frameworks
I’m using Numpy to work with some arrays and price data
I’m using Gymnasium to create the RL environment
I’m using Stable-baseline3 to implement the PPO algorithm
I’m using PyTorch for the Deep Learning backend. This is used by PPO

Application Design and Implementation
The single TradingEnv class is used in both the training of the model and the testing.
When the training.py is launched it will…
1.	Generate some synthetic pricing data to train on.
2.	It then passes the data to the TradingEnv constructor 
3.	The TradingEnv sets a bunch of default values and resets itself
4.	Then, the training model is initialized using the TradingEnv instance and “MlpPolicy”
5.	We then call the .learn() method providing the number of iterations
6.	When complete the model is saved as “SmartTradingAgent”.zip
After the training is completed. Launch the testing.py, it will…
1.	Generate some synthetic pricing data to test on.
2.	It then passes the data to the TradingEnv constructor 
3.	Once the TradingEnv is built we load up the saved training model
4.	Then, we loop through the training data and make a prediction with the .predict() method
5.	For each step we create a reward as the (portfolio value – prev portfolio value)
6.	Finally, we print a notice to the user include the step information, any actions taken and the new portfolio value
7.	The program exits when the loop finishes

Instructions For Running
1.	Optionally, create a virtual machine to containerize the development. This is not required but recommended and could help smooth out future deployments.
2.	Install your favorite IDE. I’m using Github Codespaces. It’s great for flexibility. It’s web-based and can be accessed from any computer. The downside of that is running scripts on a server has some security implications. I have also found a few libraries don’t work (such as creating GUI’s and displaying charts), without a lot of extra configurations.
3.	Optionally install the python extension for your IDE. This will include enhanced features for debugging, language support, and dedicated python environments (huge)
4.	Install the project dependencies. Python comes native with the pip package installer so, open the terminal window in your IDE. Then, use the “pip install dependency” command to install Pandas, Numpy, Stable_Baseline3, and Gymnasium
5.	Create a file called training.py and paste the code I provided in my training.py file
6.	Create a file called testing.py and paste the code I provided in my testing.py file
7.	Create a file called trading.py and paste the code I provided in my trading.py file
8.	Run the terminal command “python training.py”
9.	Run the terminal command “python testing.py”
