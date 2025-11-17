# Copyright 2014-2024 The PySCF Developers. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

'''

@author Nathan Gillispie

'''

import numpy

import scipy
import pyscf.scf
from pyscf import lib
from pyscf.scf import hf

class TESTSCF:
    '''
    '''
    def __init__(self, mf):
        self._scf = mf
        pass

def riemannian(mf):
    print('hello world')
    from pyscf import scf

    if isinstance(mf, TESTSCF):
        return mf

    assert isinstance(mf, hf.SCF)

    if mf.istype('ROHF'):
        cls = TESTSCF
    elif mf.istype('UHF'):
        cls = TESTSCF
    elif mf.istype('GHF'):
        cls = TESTSCF
    elif mf.istype('RDHF'):
        cls = TESTSCF
    elif mf.istype('DHF'):
        cls = TESTSCF
    else:
        cls = TESTSCF
    return lib.set_class(cls(mf), (cls, mf.__class__))

if __name__ == '__main__':
    from pyscf import gto, scf
    mol = gto.M(
        verbose = 5,
        output = '/dev/null',
        atom = "Li 0.0 0.0 0.0; H 1.0 0.0 0.0",
        spin = 0,
        basis = '6-31g'
    )

    mf = scf.RHF(mol)
    m3 = riemannian(mf)
    print(m3)
    print(m3.__class__)
    print(m3.__class__.__mro__)

