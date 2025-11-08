# week1 practice
# Binomial No-Arbitrage Pricing Model
# u = 3, d = 1/3, k = 800, r = 0.1, S0 = 1000, N = 100

class BINOMIAL_EUROPEAN_PRICING_MODEL:
    def __init__(self, u, d, k, r, s0, n, option_type="call"):
        self.u = u
        self.d = d
        self.k = k
        self.r = r
        self.s0 = s0
        self.n = n
        self.option_type = option_type

    def get_disc(self):
        return 1/(1+self.r)

    def get_risk_neutral_prob(self):
        p = (1 + self.r - self.d)/(self.u-self.d)
        q = 1 - p
        return p, q

    def get_payoff(self, s):
        if self.option_type == "call":
            return max(s - self.k, 0)
        elif self.option_type == "put":
            return max(self.k - s, 0)

    def get_risk_neutral_option_price(self):
        p, q = self.get_risk_neutral_prob()
        disc = self.get_disc()

        payoff_dict = dict()

        payoff_dict[self.n] = {}
        for i in range(self.n + 1):
            scale = self.u**i * self.d**(self.n - i)
            curr_val = self.s0 * scale
            payoff_dict[self.n][curr_val] = self.get_payoff(curr_val)

        for time in range(self.n - 1, -1, -1):
            payoff_dict[time] = {}
            for i in range(time + 1):
                scale = self.u**i * self.d**(time - i)
                curr_val = self.s0 * scale
                prev_v = list(payoff_dict[time + 1].values())
                down_val = prev_v[i]
                up_val = prev_v[i + 1]
                payoff_dict[time][curr_val] = disc * (p * up_val + q * down_val)

        return payoff_dict

u, d, k, r, S0, N = 3, 1/3, 800, 0.1, 1000, 5
model = BINOMIAL_EUROPEAN_PRICING_MODEL(u, d, k, r, S0, N, option_type="call")
V0 = model.get_risk_neutral_option_price()
print(V0)