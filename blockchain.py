# Initialize blochain list
blockchain = []


def get_last_blockchain_value():
    """ returns the last value of the current blockchain """
    return blockchain[-1]


def add_value(transaction_amount, last_transaction=[1]):
    """ appends a new value as well as the last blockchain value to the blockchain

        Arguments: 
            :transacation_amount: the amount that should be added.
            :last_transaction: the last blockchain transaction (default [1])
     """
    blockchain.append([last_transaction, transaction_amount])


def get_user_input():
    """ returns the input of the user (a new transaction amount) as a float"""
    return float(input('Your transaction amount please: '))


tx_amount = get_user_input()
add_value(tx_amount)

tx_amount = float(input('Your transaction amount please: '))
add_value(last_transaction=get_last_blockchain_value(), transaction_amount=tx_amount)

tx_amount = float(input('Your transaction amount please: '))
add_value(tx_amount, get_last_blockchain_value())

print(blockchain)
