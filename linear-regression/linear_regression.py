class LinearRegression:
  def __init__(self):
    self.m = None
    self.b = None

  def fit(self, X_train, y_train):
    x = np.asarray(X_train).ravel()
    y = np.asarray(y_train).ravel()

    if x.shape[0]!=y.shape[0]:
      raise ValueError("X_train and y_train must have the same the length")

    x_mean = np.mean(x)
    y_mean = np.mean(y)
    dx = x - x_mean
    dy = y - y_mean
    denominator = np.sum(dx**2)

    self.m = np.sum(dx*dy) / denominator
    self.b = y_mean - m * x_mean
    print(f"m:{self.m}, b:{self.b}")

  
  def predict(self, X_test):
    if self.m is None or self.b is None:
      raise RuntimeError("Call fit() before predict().")
    x_test = np.asarray(X_test)
    return self.m * x_test + self.b

