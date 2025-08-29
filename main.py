# This entrypoint file to be used in development. Start by reading README.md
#import mean_var_std
#from unittest import main

#print(mean_var_std.calculate([0,1,2,3,4,5,6,7,8]))

from mean_var_std import calculate
import unittest

# Prueba manual
print(calculate([0,1,2,3,4,5,6,7,8]))

# Corre las pruebas
if __name__ == "__main__":
    unittest.main(module="test_module", exit=False)

# Run unit tests automatically
#main(module='test_module', exit=False)

