# Class Diagram

```text
                 +---------------------------+
                 |     CryptoAsset (ABC)     |
                 +---------------------------+
                 | - __symbol               |
                 | - __name                 |
                 | - __quantity             |
                 | - __buy_price            |
                 +---------------------------+
                 | + invested_value         |
                 | + asset_type() [abstract]|
                 | + current_price() [abs.] |
                 | + to_dict()              |
                 +-------------+-------------+
                               |
                 +-------------+-------------+
                 |                           |
       +---------v---------+       +---------v---------+
       |   BitcoinAsset    |       |   AltcoinAsset    |
       +-------------------+       +-------------------+
       | + asset_type()    |       | + asset_type()    |
       | + current_price() |       | + current_price() |
       +-------------------+       +-------------------+

                 +---------------------------+
                 |     PortfolioManager      |
                 +---------------------------+
                 | - __assets               |
                 +---------------------------+
                 | + add_asset()            |
                 | + remove_asset()         |
                 | + total_invested()       |
                 | + total_current_value()  |
                 | + total_profit_loss()    |
                 | + simulate_price_change()|
                 | + save()                 |
                 | + load()                 |
                 +---------------------------+

                 +---------------------------+
                 |    CryptoPortfolioApp     |
                 +---------------------------+
                 | + add_crypto()            |
                 | + remove_crypto()         |
                 | + simulate()              |
                 | + save_data()             |
                 | + refresh_table()         |
                 +---------------------------+
```
