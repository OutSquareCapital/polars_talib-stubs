import polars as pl

from ._types import IntoExpr

def get_functions() -> list[str]:
    """
    Returns a list of all the functions supported by TALIB
    """
    ...

def get_function_groups() -> dict[str, list[str]]:
    """
    Returns a dict with keys of function-group names and values of lists
    of function names ie {'group_names': ['function_names']}
    """
    ...

def get_functions_output_struct() -> dict[str, list[str]]:
    """
    Returns a dict with keys of function names and keys of the output struct
    """
    ...

def ht_dcperiod(real: IntoExpr = pl.col("close")) -> pl.Expr:
    """Hilbert Transform - Dominant Cycle Period (Cycle Indicators)
    pl.col("close").ta.ht_dcperiod()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def ht_dcphase(real: IntoExpr = pl.col("close")) -> pl.Expr:
    """Hilbert Transform - Dominant Cycle Phase (Cycle Indicators)
    pl.col("close").ta.ht_dcphase()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def ht_phasor(real: IntoExpr = pl.col("close")) -> pl.Expr:
    """Hilbert Transform - Phasor Components (Cycle Indicators)
    pl.col("close").ta.ht_phasor()

    Inputs:
        real
    Outputs:
        inphase, quadrature
    """
    ...

def ht_sine(real: IntoExpr = pl.col("close")) -> pl.Expr:
    """Hilbert Transform - SineWave (Cycle Indicators)
    pl.col("close").ta.ht_sine()

    Inputs:
        real
    Outputs:
        sine, leadsine
    """
    ...

def ht_trendmode(real: IntoExpr = pl.col("close")) -> pl.Expr:
    """Hilbert Transform - Trend vs Cycle Mode (Cycle Indicators)
    pl.col("close").ta.ht_trendmode()

    Inputs:
        real
    Outputs:
        integer
    """
    ...

def add(
    real0: IntoExpr = pl.col("high"),
    real1: IntoExpr = pl.col("low"),
) -> pl.Expr:
    """Vector Arithmetic Add (Math Operators)
    pl.col("high").ta.add(pl.col("low"))

    Inputs:
        real0
        real1
    Outputs:
        real
    """
    ...

def div(
    real0: IntoExpr = pl.col("high"),
    real1: IntoExpr = pl.col("low"),
) -> pl.Expr:
    """Vector Arithmetic Div (Math Operators)
    pl.col("high").ta.div(pl.col("low"))

    Inputs:
        real0
        real1
    Outputs:
        real
    """
    ...

def max(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Highest value over a specified period (Math Operators)
    pl.col("close").ta.max(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def maxindex(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Index of highest value over a specified period (Math Operators)
    pl.col("close").ta.maxindex(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        integer
    """
    ...

def min(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Lowest value over a specified period (Math Operators)
    pl.col("close").ta.min(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def minindex(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Index of lowest value over a specified period (Math Operators)
    pl.col("close").ta.minindex(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        integer
    """
    ...

def minmax(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Lowest and highest values over a specified period (Math Operators)
    pl.col("close").ta.minmax(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        min, max
    """
    ...

def minmaxindex(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Indexes of lowest and highest values over a specified period (Math Operators)
    pl.col("close").ta.minmaxindex(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        minidx, maxidx
    """
    ...

def mult(
    real0: IntoExpr = pl.col("high"),
    real1: IntoExpr = pl.col("low"),
) -> pl.Expr:
    """Vector Arithmetic Mult (Math Operators)
    pl.col("high").ta.mult(pl.col("low"))

    Inputs:
        real0
        real1
    Outputs:
        real
    """
    ...

def sub(
    real0: IntoExpr = pl.col("high"),
    real1: IntoExpr = pl.col("low"),
) -> pl.Expr:
    """Vector Arithmetic Substraction (Math Operators)
    pl.col("high").ta.sub(pl.col("low"))

    Inputs:
        real0
        real1
    Outputs:
        real
    """
    ...

def sum(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Summation (Math Operators)
    pl.col("close").ta.sum(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def acos(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric ACos (Math Operators)
    pl.col("close").ta.acos()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def asin(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric ASin (Math Operators)
    pl.col("close").ta.asin()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def atan(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric ATan (Math Operators)
    pl.col("close").ta.atan()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def ceil(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Ceil (Math Operators)
    pl.col("close").ta.ceil()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def cos(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Cos (Math Operators)
    pl.col("close").ta.cos()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def cosh(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Cosh (Math Operators)
    pl.col("close").ta.cosh()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def exp(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Arithmetic Exp (Math Operators)
    pl.col("close").ta.exp()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def floor(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Floor (Math Operators)
    pl.col("close").ta.floor()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def ln(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Log Natural (Math Operators)
    pl.col("close").ta.ln()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def log10(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Log10 (Math Operators)
    pl.col("close").ta.log10()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def sin(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Sin (Math Operators)
    pl.col("close").ta.sin()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def sinh(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Sinh (Math Operators)
    pl.col("close").ta.sinh()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def sqrt(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Square Root (Math Operators)
    pl.col("close").ta.sqrt()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def tan(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Tan (Math Operators)
    pl.col("close").ta.tan()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def tanh(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Vector Trigonometric Tanh (Math Operators)
    pl.col("close").ta.tanh()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def adx(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Average Directional Movement Index (Momentum Indicators)
    pl.col("close").ta.adx(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def adxr(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Average Directional Movement Index Rating (Momentum Indicators)
    pl.col("close").ta.adxr(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def apo(
    real: IntoExpr = pl.col("close"),
    fastperiod: int = 12,
    slowperiod: int = 26,
    matype: int = 0,
) -> pl.Expr:
    """Absolute Price Oscillator (Momentum Indicators)
    pl.col("close").ta.apo(timeperiod=12, matype=0)

    Inputs:
        real
    Parameters:
        fastperiod: 12
        slowperiod: 26
        matype: 0
    Outputs:
        real
    """
    ...

def aroon(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Aroon (Momentum Indicators)
    pl.col("close").ta.aroon(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 14
    Outputs:
        aroondown, aroonup
    """
    ...

def aroonosc(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Aroon Oscillator (Momentum Indicators)
    pl.col("close").ta.aroonosc(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def bop(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Balance Of Power (Momentum Indicators)
    pl.col("open").ta.bop(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        real
    """
    ...

def cci(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Commodity Channel Index (Momentum Indicators)
    pl.col("close").ta.cci(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def cmo(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Chande Momentum Oscillator (Momentum Indicators)
    pl.col("close").ta.cmo(timeperiod=14)

    Inputs:
        real
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def dx(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Directional Movement Index (Momentum Indicators)
    pl.col("close").ta.dx(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def macd(
    real: IntoExpr = pl.col("close"),
    fastperiod: int = 12,
    slowperiod: int = 26,
    signalperiod: int = 9,
) -> pl.Expr:
    """Moving Average Convergence/Divergence (Momentum Indicators)
    pl.col("close").ta.macd(timeperiod=12, signalperiod=9)

    Inputs:
        real
    Parameters:
        fastperiod: 12
        slowperiod: 26
        signalperiod: 9
    Outputs:
        macd, macdsignal, macdhist
    """
    ...

def macdext(
    real: IntoExpr = pl.col("close"),
    fastperiod: int = 12,
    fastmatype: int = 0,
    slowperiod: int = 26,
    slowmatype: int = 0,
    signalperiod: int = 9,
    signalmatype: int = 0,
) -> pl.Expr:
    """MACD with controllable MA type (Momentum Indicators)
    pl.col("close").ta.macdext(timeperiod=12, signalperiod=9)

    Inputs:
        real
    Parameters:
        fastperiod: 12
        fastmatype: 0
        slowperiod: 26
        slowmatype: 0
        signalperiod: 9
        signalmatype: 0
    Outputs:
        macd, macdsignal, macdhist
    """
    ...

def macdfix(real: IntoExpr = pl.col("close"), signalperiod: int = 9) -> pl.Expr:
    """Moving Average Convergence/Divergence Fix 12/26 (Momentum Indicators)
    pl.col("close").ta.macdfix(signalperiod=9)

    Inputs:
        real
    Parameters:
        signalperiod: 9
    Outputs:
        macd, macdsignal, macdhist
    """
    ...

def mfi(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    volume: IntoExpr = pl.col("volume"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Money Flow Index (Momentum Indicators)
    pl.col("close").ta.mfi(pl.col("high"), pl.col("low"), pl.col("volume"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
        volume
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def minus_di(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Minus Directional Indicator (Momentum Indicators)
    pl.col("close").ta.minus_di(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def minus_dm(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Minus Directional Movement (Momentum Indicators)
    pl.col("high").ta.minus_dm("low", timeperiod=14)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def mom(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 10,
) -> pl.Expr:
    """Momentum (Momentum Indicators)
    pl.col("close").ta.mom(timeperiod=10)

    Inputs:
        real
    Parameters:
        timeperiod: 10
    Outputs:
        real
    """
    ...

def plus_di(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Plus Directional Indicator (Momentum Indicators)
    pl.col("close").ta.plus_di(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def plus_dm(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Plus Directional Movement (Momentum Indicators)
    pl.col("high").ta.plus_dm("low", timeperiod=14)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def ppo(
    real: IntoExpr = pl.col("close"),
    fastperiod: int = 12,
    slowperiod: int = 26,
    matype: int = 0,
) -> pl.Expr:
    """Percentage Price Oscillator (Momentum Indicators)
    pl.col("close").ta.ppo(timeperiod=12, matype=0)

    Inputs:
        real
    Parameters:
        fastperiod: 12
        slowperiod: 26
        matype: 0
    Outputs:
        real
    """
    ...

def roc(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 10,
) -> pl.Expr:
    """Rate of change : ((price/prevPrice)-1)*100 (Momentum Indicators)
    pl.col("close").ta.roc(timeperiod=10)

    Inputs:
        real
    Parameters:
        timeperiod: 10
    Outputs:
        real
    """
    ...

def rocp(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 10,
) -> pl.Expr:
    """Rate of change Percentage: (price-prevPrice)/prevPrice (Momentum Indicators)
    pl.col("close").ta.rocp(timeperiod=10)

    Inputs:
        real
    Parameters:
        timeperiod: 10
    Outputs:
        real
    """
    ...

def rocr(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 10,
) -> pl.Expr:
    """Rate of change ratio: (price/prevPrice) (Momentum Indicators)
    pl.col("close").ta.rocr(timeperiod=10)

    Inputs:
        real
    Parameters:
        timeperiod: 10
    Outputs:
        real
    """
    ...

def rocr100(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 10,
) -> pl.Expr:
    """Rate of change ratio 100 scale: (price/prevPrice)*100 (Momentum Indicators)
    pl.col("close").ta.rocr100(timeperiod=10)

    Inputs:
        real
    Parameters:
        timeperiod: 10
    Outputs:
        real
    """
    ...

def rsi(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Relative Strength Index (Momentum Indicators)
    pl.col("close").ta.rsi(timeperiod=14)

    Inputs:
        real
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def stoch(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    fastk_period: int = 5,
    slowk_period: int = 3,
    slowk_matype: int = 0,
    slowd_period: int = 3,
    slowd_matype: int = 0,
) -> pl.Expr:
    """Stochastic (Momentum Indicators)
    pl.col("close").ta.stoch(pl.col("high"), pl.col("low"), timeperiod=5)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        fastk_period: 5
        slowk_period: 3
        slowk_matype: 0
        slowd_period: 3
        slowd_matype: 0
    Outputs:
        slowk, slowd
    """
    ...

def stochf(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    fastk_period: int = 5,
    fastd_period: int = 3,
    fastd_matype: int = 0,
) -> pl.Expr:
    """Stochastic Fast (Momentum Indicators)
    pl.col("close").ta.stochf(pl.col("high"), pl.col("low"), timeperiod=5)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        fastk_period: 5
        fastd_period: 3
        fastd_matype: 0
    Outputs:
        fastk, fastd
    """
    ...

def stochrsi(
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
    fastk_period: int = 5,
    fastd_period: int = 3,
    fastd_matype: int = 0,
) -> pl.Expr:
    """Stochastic Relative Strength Index (Momentum Indicators)
    pl.col("close").ta.stochrsi(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
        fastk_period: 5
        fastd_period: 3
        fastd_matype: 0
    Outputs:
        fastk
        fastd
    """
    ...

def trix(price: IntoExpr = pl.col("close"), timeperiod: int = 30) -> pl.Expr:
    """1-day Rate-Of-Change (ROC) of a Triple Smooth EMA (Momentum Indicators)
    pl.col("close").ta.trix(timeperiod=30)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def ultosc(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod1: int = 7,
    timeperiod2: int = 14,
    timeperiod3: int = 28,
) -> pl.Expr:
    """Ultimate Oscillator (Momentum Indicators)
    pl.col("close").ta.ultosc(pl.col("high"), pl.col("low"), timeperiod1=7, timeperiod2=14, timeperiod3=28)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod1: 7
        timeperiod2: 14
        timeperiod3: 28
    Outputs:
        real
    """
    ...

def willr(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Williams' %R (Momentum Indicators)
    pl.col("close").ta.willr(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def bbands(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 5,
    nbdevup: float = 2.0,
    nbdevdn: float = 2.0,
    matype: int = 0,
) -> pl.Expr:
    """Bollinger Bands (Overlap Studies)
    pl.col("close").ta.bbands(timeperiod=5, nbdevup=2.0, nbdevdn=2.0, matype=0)

    Inputs:
        real
    Parameters:
        timeperiod: 5
        nbdevup: 2.0
        nbdevdn: 2.0
        matype: 0
    Outputs:
        upperband, middleband, lowerband
    """
    ...

def dema(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Double Exponential Moving Average (Overlap Studies)
    pl.col("close").ta.dema(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def ema(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Exponential Moving Average (Overlap Studies)
    pl.col("close").ta.ema(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def ht_trendline(
    real: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Hilbert Transform - Instantaneous Trendline (Overlap Studies)
    pl.col("close").ta.ht_trendline()

    Inputs:
        real
    Outputs:
        real
    """
    ...

def kama(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Kaufman Adaptive Moving Average (Overlap Studies)
    pl.col("close").ta.kama(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def mama(
    real: IntoExpr = pl.col("close"),
    fastlimit: float = 0.5,
    slowlimit: float = 0.05,
) -> pl.Expr:
    """MESA Adaptive Moving Average (Overlap Studies)
    pl.col("close").ta.mama(fastlimit=0.5, slowlimit=0.05)

    Inputs:
        real
    Parameters:
        fastlimit: 0.5
        slowlimit: 0.05
    Outputs:
        mama, fama
    """
    ...

def mavp(
    real: IntoExpr = pl.col("close"),
    periods: IntoExpr = pl.col("periods"),
    minperiod: int = 2,
    maxperiod: int = 30,
    matype: int = 0,
) -> pl.Expr:
    """Moving average with variable period (Overlap Studies)
    pl.col("close").ta.mavp(pl.col("periods"), minperiod=2, maxperiod=30, matype=0)

    Inputs:
        real
        periods
    Parameters:
        minperiod: 2
        maxperiod: 30
        matype: 0
    Outputs:
        real
    """
    ...

def midpoint(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """MidPoint over period (Overlap Studies)
    pl.col("close").ta.midpoint(timeperiod=14)

    Inputs:
        real
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def midprice(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Midpoint Price over period (Overlap Studies)
    pl.col("high").ta.midprice("low", timeperiod=14)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 14
    Outputs:
        real
    """
    ...

def sar(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    acceleration: float = 0.02,
    maximum: float = 0.2,
) -> pl.Expr:
    """Parabolic SAR (Overlap Studies)
    pl.col("high").ta.sar("low", acceleration=0.02, maximum=0.2)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        acceleration: 0.02
        maximum: 0.2
    Outputs:
        real
    """
    ...

def sarext(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    startvalue: float = 0,
    offsetonreverse: float = 0,
    accelerationinitlong: float = 0.02,
    accelerationlong: float = 0.02,
    accelerationmaxlong: float = 0.2,
    accelerationinitshort: float = 0.02,
    accelerationshort: float = 0.02,
    accelerationmaxshort: float = 0.2,
) -> pl.Expr:
    """Parabolic SAR - Extended (Overlap Studies)
    pl.col("high").ta.sarext("low", startvalue=0, offsetonreverse=0, accelerationinitlong=0.02, accelerationlong=0.02, accelerationmaxlong=0.2, accelerationinitshort=0.02, accelerationshort=0.02, accelerationmaxshort=0.2)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        startvalue: 0
        offsetonreverse: 0
        accelerationinitlong: 0.02
        accelerationlong: 0.02
        accelerationmaxlong: 0.2
        accelerationinitshort: 0.02
        accelerationshort: 0.02
        accelerationmaxshort: 0.2
    Outputs:
        real
    """
    ...

def sma(real: IntoExpr = pl.col("close"), timeperiod: int = 30) -> pl.Expr:
    """Simple Moving Average (Overlap Studies)
    pl.col("close").ta.sma(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def ma(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
    matype: int = 0,
) -> pl.Expr:
    """Moving average (Overlap Studies)
    pl.col("close").ta.ma(timeperiod=30, matype=0)

    Inputs:
        real
    Parameters:
        timeperiod: 30
        matype: 0
    Outputs:
        real
    """
    ...

def t3(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 5,
    vfactor: float = 0.7,
) -> pl.Expr:
    """Triple Exponential Moving Average (Overlap Studies)
    pl.col("close").ta.t3(timeperiod=5, vfactor=0.7)

    Inputs:
        real
    Parameters:
        timeperiod: 5
        vfactor: 0.7
    Outputs:
        real
    """
    ...

def tema(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Triple Exponential Moving Average (Overlap Studies)
    pl.col("close").ta.tema(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def trima(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Triangular Moving Average (Overlap Studies)
    pl.col("close").ta.trima(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def wma(
    real: IntoExpr = pl.col("close"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Weighted Moving Average (Overlap Studies)
    pl.col("close").ta.wma(timeperiod=30)

    Inputs:
        real
    Parameters:
        timeperiod: 30
    Outputs:
        real
    """
    ...

def cdl2crows(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Two Crows (Pattern Recognition)
    pl.col("open").ta.cdl2crows(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3blackcrows(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three Black Crows (Pattern Recognition)
    pl.col("open").ta.cdl3blackcrows(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3inside(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three Inside Up/Down (Pattern Recognition)
    pl.col("open").ta.cdl3inside(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3linestrike(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three-Line Strike  (Pattern Recognition)
    pl.col("open").ta.cdl3linestrike(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3outside(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three Outside Up/Down (Pattern Recognition)
    pl.col("open").ta.cdl3outside(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3starsinsouth(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three Stars In The South (Pattern Recognition)
    pl.col("open").ta.cdl3starsinsouth(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdl3whitesoldiers(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Three Advancing White Soldiers (Pattern Recognition)
    pl.col("open").ta.cdl3whitesoldiers(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlabandonedbaby(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Abandoned Baby (Pattern Recognition)
    pl.col("open").ta.cdlabandonedbaby(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.3
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdladvanceblock(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Advance Block (Pattern Recognition)
    pl.col("open").ta.cdladvanceblock(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlbelthold(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Belt-hold (Pattern Recognition)
    pl.col("open").ta.cdlbelthold(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlbreakaway(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Breakaway (Pattern Recognition)
    pl.col("open").ta.cdlbreakaway(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlclosingmarubozu(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Closing Marubozu (Pattern Recognition)
    pl.col("open").ta.cdlclosingmarubozu(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlconcealbabyswall(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Concealing Baby Swallow (Pattern Recognition)
    pl.col("open").ta.cdlconcealbabyswall(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlcounterattack(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Counterattack (Pattern Recognition)
    pl.col("open").ta.cdlcounterattack(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdldarkcloudcover(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Dark Cloud Cover (Pattern Recognition)
    pl.col("open").ta.cdldarkcloudcover(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.5
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdldoji(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Doji (Pattern Recognition)
    pl.col("open").ta.cdldoji(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdldojistar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Doji Star (Pattern Recognition)
    pl.col("open").ta.cdldojistar(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdldragonflydoji(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Dragonfly Doji (Pattern Recognition)
    pl.col("open").ta.cdldragonflydoji(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlengulfing(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Engulfing Pattern (Pattern Recognition)
    pl.col("open").ta.cdlengulfing(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdleveningdojistar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Evening Doji Star (Pattern Recognition)
    pl.col("open").ta.cdleveningdojistar(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.3
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdleveningstar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Evening Star (Pattern Recognition)
    pl.col("open").ta.cdleveningstar(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.3
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlgapsidesidewhite(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Up/Down-gap side-by-side white lines (Pattern Recognition)
    pl.col("open").ta.cdlgapsidesidewhite(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlgravestonedoji(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Gravestone Doji (Pattern Recognition)
    pl.col("open").ta.cdlgravestonedoji(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhammer(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Hammer (Pattern Recognition)
    pl.col("open").ta.cdlhammer(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhangingman(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Hanging Man (Pattern Recognition)
    pl.col("open").ta.cdlhangingman(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlharami(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Harami Pattern (Pattern Recognition)
    pl.col("open").ta.cdlharami(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlharamicross(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Harami Cross Pattern (Pattern Recognition)
    pl.col("open").ta.cdlharamicross(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhighwave(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """High-Wave Candle (Pattern Recognition)
    pl.col("open").ta.cdlhighwave(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhikkake(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Hikkake Pattern (Pattern Recognition)
    pl.col("open").ta.cdlhikkake(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhikkakemod(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Modified Hikkake Pattern (Pattern Recognition)
    pl.col("open").ta.cdlhikkakemod(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlhomingpigeon(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Homing Pigeon (Pattern Recognition)
    pl.col("open").ta.cdlhomingpigeon(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlidentical3crows(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Identical Three Crows (Pattern Recognition)
    pl.col("open").ta.cdlidentical3crows(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlinneck(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """In-Neck Pattern (Pattern Recognition)
    pl.col("open").ta.cdlinneck(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlinvertedhammer(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Inverted Hammer (Pattern Recognition)
    pl.col("open").ta.cdlinvertedhammer(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlkicking(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Kicking (Pattern Recognition)
    pl.col("open").ta.cdlkicking(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlkickingbylength(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Kicking - bull/bear determined by the longer marubozu (Pattern Recognition)
    pl.col("open").ta.cdlkickingbylength(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlladderbottom(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Ladder Bottom (Pattern Recognition)
    pl.col("open").ta.cdlladderbottom(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdllongleggeddoji(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Long Legged Doji (Pattern Recognition)
    pl.col("open").ta.cdllongleggeddoji(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdllongline(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Long Line Candle (Pattern Recognition)
    pl.col("open").ta.cdllongline(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlmarubozu(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Marubozu (Pattern Recognition)
    pl.col("open").ta.cdlmarubozu(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlmatchinglow(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Matching Low (Pattern Recognition)
    pl.col("open").ta.cdlmatchinglow(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlmathold(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Mat Hold (Pattern Recognition)
    pl.col("open").ta.cdlmathold(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.5
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlmorningdojistar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Morning Doji Star (Pattern Recognition)
    pl.col("open").ta.cdlmorningdojistar(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.3
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlmorningstar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    penetration: float = 0.3,
) -> pl.Expr:
    """Morning Star (Pattern Recognition)
    pl.col("open").ta.cdlmorningstar(pl.col("high"), pl.col("low"), pl.col("close"), penetration=0.3)

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Parameters:
        penetration: 0.3
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlonneck(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """On-Neck Pattern (Pattern Recognition)
    pl.col("open").ta.cdlonneck(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlpiercing(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Piercing Pattern (Pattern Recognition)
    pl.col("open").ta.cdlpiercing(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlrickshawman(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Rickshaw Man (Pattern Recognition)
    pl.col("open").ta.cdlrickshawman(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlrisefall3methods(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Rising/Falling Three Methods (Pattern Recognition)
    pl.col("open").ta.cdlrisefall3methods(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlseparatinglines(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Separating Lines (Pattern Recognition)
    pl.col("open").ta.cdlseparatinglines(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlshootingstar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Shooting Star (Pattern Recognition)
    pl.col("open").ta.cdlshootingstar(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlshortline(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Short Line Candle (Pattern Recognition)
    pl.col("open").ta.cdlshortline(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlspinningtop(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Spinning Top (Pattern Recognition)
    pl.col("open").ta.cdlspinningtop(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlstalledpattern(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Stalled Pattern (Pattern Recognition)
    pl.col("open").ta.cdlstalledpattern(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlsticksandwich(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Stick Sandwich (Pattern Recognition)
    pl.col("open").ta.cdlsticksandwich(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdltakuri(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Takuri (Dragonfly Doji with very long lower shadow) (Pattern Recognition)
    pl.col("open").ta.cdltakuri(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdltasukigap(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Tasuki Gap (Pattern Recognition)
    pl.col("open").ta.cdltasukigap(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlthrusting(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Thrusting Pattern (Pattern Recognition)
    pl.col("open").ta.cdlthrusting(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdltristar(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Tristar Pattern (Pattern Recognition)
    pl.col("open").ta.cdltristar(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlunique3river(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Unique 3 River (Pattern Recognition)
    pl.col("open").ta.cdlunique3river(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlupsidegap2crows(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Upside Gap Two Crows (Pattern Recognition)
    pl.col("open").ta.cdlupsidegap2crows(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def cdlxsidegap3methods(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Upside/Downside Gap Three Methods (Pattern Recognition)
    pl.col("open").ta.cdlxsidegap3methods(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        integer (values are -100, 0 or 100)

    """
    ...

def avgprice(
    open: IntoExpr = pl.col("open"),
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Average Price
    pl.col("open").ta.avgprice(pl.col("high"), pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['open', 'high', 'low', 'close']
    Outputs:
        avgprice

    """
    ...

def medprice(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
) -> pl.Expr:
    """Median Price
    pl.col("high").ta.medprice(pl.col("low"))

    Inputs:
        prices: ['high', 'low']
    Outputs:
        medprice

    """
    ...

def typprice(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Typical Price
    pl.col("high").ta.typprice(pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['high', 'low', 'close']
    Outputs:
        typprice

    """
    ...

def wclprice(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """Weighted Close Price
    pl.col("high").ta.wclprice(pl.col("low"), pl.col("close"))

    Inputs:
        prices: ['high', 'low', 'close']
    Outputs:
        wclprice

    """
    ...

def beta(
    price0: IntoExpr = pl.col("high"),
    price1: IntoExpr = pl.col("low"),
    timeperiod: int = 5,
) -> pl.Expr:
    """Beta
    pl.col("high").ta.beta(pl.col("low"), timeperiod=5)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 5
    Outputs:
        beta
    """
    ...

def correl(
    price0: IntoExpr = pl.col("high"),
    price1: IntoExpr = pl.col("low"),
    timeperiod: int = 30,
) -> pl.Expr:
    """Pearson's Correlation Coefficient (r)
    pl.col("high").ta.correl(pl.col("low"), timeperiod=30)

    Inputs:
        prices: ['high', 'low']
    Parameters:
        timeperiod: 30
    Outputs:
        correl
    """
    ...

def linearreg(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Linear Regression
    pl.col("close").ta.linearreg(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
    Outputs:
        linearreg
    """
    ...

def linearreg_angle(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Linear Regression Angle
    pl.col("close").ta.linearreg_angle(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
    Outputs:
        linearreg_angle
    """
    ...

def linearreg_intercept(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Linear Regression Intercept
    pl.col("close").ta.linearreg_intercept(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
    Outputs:
        linearreg_intercept
    """
    ...

def linearreg_slope(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Linear Regression Slope
    pl.col("close").ta.linearreg_slope(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
    Outputs:
        linearreg_slope
    """
    ...

def stddev(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 5,
    nbdev: float = 1,
) -> pl.Expr:
    """Standard Deviation
    pl.col("close").ta.stddev(timeperiod=5, nbdev=1)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 5
        nbdev: 1
    Outputs:
        stddev
    """
    ...

def tsf(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Time Series Forecast
    pl.col("close").ta.tsf(timeperiod=14)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 14
    Outputs:
        tsf
    """
    ...

def var(
    price: IntoExpr = pl.col("close"),
    timeperiod: int = 5,
    nbdev: float = 1,
) -> pl.Expr:
    """Variance
    pl.col("close").ta.var(timeperiod=5, nbdev=1)

    Inputs:
        prices: ['close']
    Parameters:
        timeperiod: 5
        nbdev: 1
    Outputs:
        var
    """
    ...

def atr(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Average True Range (Volatility Indicators)
    pl.col("close").ta.atr(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        atr
    """
    ...

def natr(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    timeperiod: int = 14,
) -> pl.Expr:
    """Normalized Average True Range (Volatility Indicators)
    pl.col("close").ta.natr(pl.col("high"), pl.col("low"), timeperiod=14)

    Inputs:
        prices: ['high', 'low', 'close']
    Parameters:
        timeperiod: 14
    Outputs:
        natr
    """
    ...

def trange(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
) -> pl.Expr:
    """True Range (Volatility Indicators)
    pl.col("close").ta.trange(pl.col("high"), pl.col("low"))

    Inputs:
        prices: ['high', 'low', 'close']
    Outputs:
        trange
    """
    ...

def ad(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    volume: IntoExpr = pl.col("volume"),
) -> pl.Expr:
    """Chaikin A/D Line (Volume Indicators)
    pl.col("close").ta.ad(pl.col("high"), pl.col("low"), pl.col("volume"))

    Inputs:
        prices: ['high', 'low', 'close', 'volume']
    Outputs:
        ad
    """
    ...

def adosc(
    high: IntoExpr = pl.col("high"),
    low: IntoExpr = pl.col("low"),
    close: IntoExpr = pl.col("close"),
    volume: IntoExpr = pl.col("volume"),
    fastperiod: int = 3,
    slowperiod: int = 10,
) -> pl.Expr:
    """Chaikin A/D Oscillator (Volume Indicators)
    pl.col("close").ta.adosc(pl.col("high"), pl.col("low"), pl.col("volume"), fastperiod=3, slowperiod=10)

    Inputs:
        prices: ['high', 'low', 'close', 'volume']
    Parameters:
        fastperiod: 3
        slowperiod: 10
    Outputs:
        adosc
    """
    ...

def obv(
    close: IntoExpr = pl.col("close"),
    volume: IntoExpr = pl.col("volume"),
) -> pl.Expr:
    """On Balance Volume (Volume Indicators)
    pl.col("close").ta.obv(pl.col("volume"))

    Inputs:
        prices: ['close', 'volume']
    Outputs:
        obv
    """
    ...
