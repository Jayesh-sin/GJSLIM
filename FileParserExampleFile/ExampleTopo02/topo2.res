  
 +------------------------------------------------------------------------------+
 |                                                                              |
 |           This is the PERMAS Education Edition, which is intended            |
 |           for testing and demonstration purposes only and which is           |
 |           expressly not licensed for commercial use. If you want             |
 |           to get a commercial license of PERMAS, please contact              |
 |                                                                              |
 |                         INTES GmbH                                           |
 |                         Breitwiesenstrasse 28                                |
 |                         D-70565 Stuttgart                                    |
 |                         Phone: (49)-711-784 99-0                             |
 |                         Fax:   (49)-711-784 9910                             |
 |                         E-mail: sales@intes.de                               |
 |                                                                              |
 |           or your local PERMAS distributor.                                  |
 |                                                                              |
 |           Permission is granted to make & distribute copies of this          |
 |           PERMAS Education Edition provided this permission notice           |
 |           and the above license notice are preserved in all copies.          |
 |                                                                              |
 +------------------------------------------------------------------------------+
  
 +------------------------------------------------------------------------------+
 |                                 P E R M A S                                  |
 |                     Education Edition Version 20.00.333                      |
 |                        Distributed by INTES Stuttgart                        |
 |                     Date: 27-Jun-25 12:00:39 (PID=24376)                     |
 |                    +-----------------------------------+                     |
 |                    |               topo2               |                     |
 |                    +-----------------------------------+                     |
 |              Site: amirhossein.isfahani rwth-aachen.de (3732/1)              |
 |                   Host: AMIR / Windows 10 Pro-AMD64-19045                    |
 |         16 core AMD Ryzen 7 5700G with Radeon Graphics / 13.90 GiByte        |
 |                          Code: M9v20 (F90, 32 bpw)                           |
 +------------------------------------------------------------------------------+
  
 *W* 115/1230 Wrong checksum for global PERMAS format file 'C:\Program
              Files\INTES\EDU\etc\formats'
              (file does not match current PERMAS version).
              MD5-File = F5A40F1208F71952948E658EC1E7E204
              MD5-Vers = 49D53B52C932B2D033E747375D03160F
 >>>>>> Start reading 'topo2.dat'
 1              $ENTER COMPONENT  NAME = MOUNTING  DOFTYPE = DISP MATH
 3                 $SITUATION  NAME = STATIC
 4                 $END SITUATION
 6                 $STRUCTURE
 8                    $ELEMENT TYPE = HEXE8  ESET = PART_A
 6010                 $NSET NAME = LOAD_NODES
 6013                 $NSET NAME = SUPPORT
 6027                 $COOR
 13085             $END STRUCTURE
 13087             $CONSTRAINTS
 13089                $SUPPRESS  DOFS = 1,2,3  DOFTYPE = DISP
 13092             $END CONSTRAINTS
 13094             $SYSTEM
 13096                $ELPROP
 13099             $END SYSTEM
 13101             $LOADING
 13103                $CONLOAD  LPAT = 1  DOFTYPE = DISP
 13107             $END LOADING
 13109          $EXIT COMPONENT
 13111          $ENTER MATERIAL
 13113             $MATERIAL  NAME = STAHL
 13115                $ELASTIC  GENERAL  INPUT = DATA
 13118                $DENSITY  GENERAL  INPUT = DATA
 13121             $END MATERIAL
 13123          $EXIT MATERIAL
 13125          $FIN
 <<<<<< Returning from 'topo2.dat'
 >>>>>> Start reading 'topo2-topo.dat'
 1              $ENTER COMPONENT  NAME = MOUNTING  DOFTYPE = DISP MATH
 3                 $SITUATION  NAME = TOPO  CONNECTED = STATIC
 4                 $END SITUATION
 6                 $STRUCTURE
 8                    $DELEMENT TYPE = DTOPO
 11                   $RELDIR  SHRINK = BOTH
 14                   $RSYS CART
 19                   $DESYMM  TYPE = PLANAR
 22                $END STRUCTURE
 24                $SYSTEM
 26                   $DSVVAL
 29                   $DVTPAR  DEID = 1  KIND = POWER    FILL = VAR
 32                $END SYSTEM
 34                $MODIFICATION
 36                   $DSVLIMIT
 39                   $DSVMLIM
 42                   $DSVFILT  TYPE = TOPO
 45                   $DCONSTRAINT COMPLIANCE  TYPE = GLOBAL  SITUATION = STATIC  LPAT = ALL
 46                        &      DATTYPE = REAL
 49                   $DOBJECT  CONSTRAINT = CMPL
 51                $END MODIFICATION
 53             $EXIT COMPONENT
 55             $FIN
 <<<<<< Returning from 'topo2-topo.dat'
  
 > Characteristics of component MOUNTING
 +-------------------------------+-------------+--------------------+--------------------+
 |                               |      Number |  Lowest Identifier | Highest Identifier |
 |-------------------------------+-------------+--------------------+--------------------|
 | Nodes                         |        7056 |                  1 |               7117 |
 | Elements                      |        6000 |                322 |               6321 |
 +-------------------------------+-------------+--------------------+--------------------+
  
 > Elements used in component MOUNTING
 +----------------------+----------------------+
 |   No. of Elements    |     Element Type     |
 |----------------------+----------------------|
 |                 6000 | HEXE8                |
 +----------------------+----------------------+
  
 > Design model characteristics of component MOUNTING
 +--------------------------+-------------+--------------------+--------------------+
 |                          |      Number |  Lowest Identifier | Highest Identifier |
 |--------------------------+-------------+--------------------+--------------------|
 | Design Variables         |        9601 |                  1 |               9601 |
 | Design Elements          |           1 |                  1 |                  1 |
 +--------------------------+-------------+--------------------+--------------------+
  
 > Design elements used in component MOUNTING
 +----------------------+----------------------+
 |No. of Design elements| Design element Type  |
 |----------------------+----------------------|
 |                    1 | DTOPO                |
 +----------------------+----------------------+
  
 > Material reference in system variant DFLTSYST of component MOUNTING
 +----------------------+----------------------+
 |   No. of Elements    |       Material       |
 |----------------------+----------------------|
 |                 6000 | STAHL                |
 +----------------------+----------------------+
  
 *C* 345/1050 Constraint definition missing! Constraint CMPL is used as objective
              function in component MOUNTING variant DFLTMOD
  
 > Constraints of component MOUNTING in variant DFLTMOD
 +--------------------+--------------------+
 | No. of Constraints |  Constraint type   |
 |--------------------+--------------------|
 |                  1 | COMPLIANCE         |
 +--------------------+--------------------+
  
 *C* 320/0023 Situation STATIC activated in component MOUNTING
  
  
 > Degree of freedom information for doftype DISP in situation STATIC of component MOUNTING
 +----------------------+----------------------+
 |       Freedom        |     No. of DOFs      |
 |----------------------+----------------------|
 | local                |                20958 |
 | suppress             |                  210 |
 +----------------------+----------------------+
  
 *C* 320/0023 Situation TOPO activated in component MOUNTING
 *W* 103/0477 Insufficient memory for fast table sort, using out-of core version
              Needed memory [MiB] is 8.772, available memory: 8.392
 *C* 320/0023 Situation STATIC activated in component MOUNTING
 *C* 320/0023 Situation TOPO activated in component MOUNTING
 *W* 365/0071 ACP_MODE = GLOBAL not supported for default parameter
              TOPOVAR = MAPPED, switching to ACP_MODE = LOCAL
 *C* 320/0023 Situation STATIC activated in component MOUNTING
 *C* 320/0023 Situation TOPO activated in component MOUNTING
 *C* 396/0221 Using optimization METHOD = ACP in situation TOPO of component
              MOUNTING
  
 --- Task Loop: 1 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  9.27880E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  9.27880E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -4.03204E-06 -3.58368E-06 -1.32061E-05
           6793 -5.40850E-07  1.09643E-05  3.01648E-06
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521771E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001282E-03 |     800.028992E-03 |     399.997589E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    4.830199E+03 :   -2.713073E+03 :   -1.356534E+03 |
 |     : Iyy : Iyz |                 :    4.362600E+03 :   -1.446949E+03 |
 |     :     : Izz |                 :                 :    7.259154E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.0003E-01, 4.0000E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.212581E+03 :   93.261719E-03 :   -8.544922E-03 |
 |     : Iyy : Iyz |                 :    1.095620E+03 :   61.279297E-03 |
 |     :     : Izz |                 :                 :    1.821505E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 2 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  5.70211E-13 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  5.70211E-13  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -2.47722E-06 -2.11392E-06 -8.70225E-06
           6793 -6.44650E-07  5.42860E-06  7.53993E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.182140E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998840E-03 |     820.758118E-03 |     393.619598E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    4.623097E+03 :   -2.574386E+03 :   -1.234631E+03 |
 |     : Iyy : Iyz |                 :    4.015468E+03 :   -1.321948E+03 |
 |     :     : Izz |                 :                 :    6.889888E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.2076E-01, 3.9362E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.157858E+03 :    3.906250E-03 :   -3.906250E-03 |
 |     : Iyy : Iyz |                 :    1.015056E+03 :   29.161011E+00 |
 |     :     : Izz |                 :                 :    1.720168E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 3 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  3.01092E-13 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  3.01092E-13  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.59435E-06 -1.33647E-06 -5.99268E-06
           6793 -6.00652E-07  2.90206E-06 -4.98053E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.223098E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.997131E-03 |     835.856018E-03 |     389.294739E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    4.790617E+03 :   -2.647426E+03 :   -1.233020E+03 |
 |     : Iyy : Iyz |                 :    4.043177E+03 :   -1.313448E+03 |
 |     :     : Izz |                 :                 :    7.094697E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.3586E-01, 3.8929E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.200115E+03 :   -9.765625E-03 :   -2.075195E-03 |
 |     : Iyy : Iyz |                 :    1.027690E+03 :   60.723877E+00 |
 |     :     : Izz |                 :                 :    1.768732E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 4 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.22204E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.22204E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.14202E-06 -9.59279E-07 -4.53655E-06
           6793 -5.40390E-07  1.73297E-06 -3.24162E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.340233E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001221E-03 |     845.331299E-03 |     385.796143E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    4.997557E+03 :   -2.751704E+03 :   -1.255839E+03 |
 |     : Iyy : Iyz |                 :    4.148493E+03 :   -1.321304E+03 |
 |     :     : Izz |                 :                 :    7.381133E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.4533E-01, 3.8580E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.250097E+03 :    1.953125E-03 :   -2.685547E-03 |
 |     : Iyy : Iyz |                 :    1.061110E+03 :   94.157227E+00 |
 |     :     : Izz |                 :                 :    1.838279E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 5 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.42713E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.42713E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -8.90656E-07 -7.70012E-07 -3.75570E-06
           6793 -4.94342E-07  1.12624E-06 -4.57664E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.411929E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998657E-03 |     853.354858E-03 |     380.917572E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.124694E+03 :   -2.823707E+03 :   -1.260436E+03 |
 |     : Iyy : Iyz |                 :    4.212039E+03 :   -1.308036E+03 |
 |     :     : Izz |                 :                 :    7.576346E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.5335E-01, 3.8092E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.271700E+03 :   -6.347656E-03 :   -1.831055E-03 |
 |     : Iyy : Iyz |                 :    1.090175E+03 :  126.096680E+00 |
 |     :     : Izz |                 :                 :    1.881814E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 6 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.14868E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.14868E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -7.12983E-07 -6.64733E-07 -3.24788E-06
           6793 -4.39170E-07  7.89432E-07 -5.26988E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.447871E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.000610E-03 |     863.494812E-03 |     373.909637E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.207716E+03 :   -2.880540E+03 :   -1.247327E+03 |
 |     : Iyy : Iyz |                 :    4.248610E+03 :   -1.283893E+03 |
 |     :     : Izz |                 :                 :    7.732586E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.6349E-01, 3.7391E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.269430E+03 :   -2.441406E-03 :  244.140625E-06 |
 |     : Iyy : Iyz |                 :    1.124828E+03 :  152.187256E+00 |
 |     :     : Izz |                 :                 :    1.914219E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 7 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -6.44107E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -6.44107E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -5.46412E-07 -6.07324E-07 -2.83149E-06
           6793 -3.51474E-07  5.80868E-07 -5.43094E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.465424E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998962E-03 |     875.131165E-03 |     363.875275E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.265635E+03 :   -2.930872E+03 :   -1.218645E+03 |
 |     : Iyy : Iyz |                 :    4.277801E+03 :   -1.250417E+03 |
 |     :     : Izz |                 :                 :    7.887415E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.7513E-01, 3.6388E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.254524E+03 :   -2.197266E-03 :   -3.173828E-03 |
 |     : Iyy : Iyz |                 :    1.174761E+03 :  171.546753E+00 |
 |     :     : Izz |                 :                 :    1.955755E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 8 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.61702E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.61702E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -3.88475E-07 -5.46945E-07 -2.38555E-06
           6793 -2.45595E-07  4.35961E-07 -4.80336E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.485149E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.997803E-03 |     890.032532E-03 |     350.068970E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.334197E+03 :   -2.993941E+03 :   -1.177584E+03 |
 |     : Iyy : Iyz |                 :    4.314331E+03 :   -1.211931E+03 |
 |     :     : Izz |                 :                 :    8.088654E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 8.9003E-01, 3.5007E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.231604E+03 :   -3.173828E-03 :   -3.906250E-03 |
 |     : Iyy : Iyz |                 :    1.241801E+03 :  185.519897E+00 |
 |     :     : Izz |                 :                 :    2.012826E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 9 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.51843E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.51843E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -2.61884E-07 -4.72748E-07 -1.96894E-06
           6793 -1.48518E-07  3.65221E-07 -3.86809E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.500750E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.000549E-03 |     901.247620E-03 |     333.537994E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.380294E+03 :   -3.042213E+03 :   -1.125880E+03 |
 |     : Iyy : Iyz |                 :    4.344667E+03 :   -1.156130E+03 |
 |     :     : Izz |                 :                 :    8.283855E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.0125E-01, 3.3354E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.223876E+03 :    6.347656E-03 : -488.281250E-06 |
 |     : Iyy : Iyz |                 :    1.312294E+03 :  196.796631E+00 |
 |     :     : Izz |                 :                 :    2.096458E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 10 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -6.80700E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -6.80700E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -2.06070E-07 -4.06262E-07 -1.62820E-06
           6793 -1.02744E-07  3.47947E-07 -2.83108E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.517091E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001221E-03 |     903.998169E-03 |     320.189453E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.386349E+03 :   -3.062575E+03 :   -1.084745E+03 |
 |     : Iyy : Iyz |                 :    4.378317E+03 :   -1.101627E+03 |
 |     :     : Izz |                 :                 :    8.420113E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.0400E-01, 3.2019E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.231826E+03 :   11.474609E-03 :  244.140625E-06 |
 |     : Iyy : Iyz |                 :    1.374347E+03 :  205.848022E+00 |
 |     :     : Izz |                 :                 :    2.187816E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 11 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  4.71445E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  4.71445E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.92251E-07 -3.58544E-07 -1.40769E-06
           6793 -9.34493E-08  3.41017E-07 -2.15604E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.518655E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.000916E-03 |     907.508301E-03 |     310.624115E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.390316E+03 :   -3.075544E+03 :   -1.052699E+03 |
 |     : Iyy : Iyz |                 :    4.388554E+03 :   -1.062768E+03 |
 |     :     : Izz |                 :                 :    8.508051E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.0751E-01, 3.1062E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.232888E+03 :   -2.441406E-03 :    4.394531E-03 |
 |     : Iyy : Iyz |                 :    1.410811E+03 :  211.014038E+00 |
 |     :     : Izz |                 :                 :    2.244866E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 12 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.76463E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.76463E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.87278E-07 -3.28429E-07 -1.28512E-06
           6793 -9.13686E-08  3.39289E-07 -1.77158E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.515058E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999023E-03 |     910.855286E-03 |     305.522797E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.397327E+03 :   -3.084423E+03 :   -1.034593E+03 |
 |     : Iyy : Iyz |                 :    4.388360E+03 :   -1.042977E+03 |
 |     :     : Izz |                 :                 :    8.557121E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.1086E-01, 3.0552E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.229922E+03 :   -3.662109E-03 :   -4.028320E-03 |
 |     : Iyy : Iyz |                 :    1.427192E+03 :  213.505371E+00 |
 |     :     : Izz |                 :                 :    2.271456E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 13 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.22213E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.22213E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.83433E-07 -3.06586E-07 -1.19972E-06
           6793 -8.97080E-08  3.37577E-07 -1.52244E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.519682E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.002686E-03 |     914.100891E-03 |     302.216125E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.417667E+03 :   -3.098584E+03 :   -1.024441E+03 |
 |     : Iyy : Iyz |                 :    4.394650E+03 :   -1.033908E+03 |
 |     :     : Izz |                 :                 :    8.609529E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.1410E-01, 3.0222E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.228306E+03 :   11.230469E-03 :    3.295898E-03 |
 |     : Iyy : Iyz |                 :    1.439508E+03 :  214.681519E+00 |
 |     :     : Izz |                 :                 :    2.290631E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 14 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.66160E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  1.66160E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.79987E-07 -2.90049E-07 -1.13607E-06
           6793 -8.77999E-08  3.35345E-07 -1.34681E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.522134E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999756E-03 |     918.197266E-03 |     299.574341E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.442015E+03 :   -3.114160E+03 :   -1.016036E+03 |
 |     : Iyy : Iyz |                 :    4.397597E+03 :   -1.029007E+03 |
 |     :     : Izz |                 :                 :    8.657790E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.1820E-01, 2.9957E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.223628E+03 :   -2.685547E-03 : -122.070313E-06 |
 |     : Iyy : Iyz |                 :    1.448061E+03 :  214.888916E+00 |
 |     :     : Izz |                 :                 :    2.301543E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 15 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -9.78417E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -9.78417E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.77318E-07 -2.77422E-07 -1.08547E-06
           6793 -8.62450E-08  3.33319E-07 -1.20490E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.522378E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001770E-03 |     921.648071E-03 |     297.544464E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.461180E+03 :   -3.126025E+03 :   -1.009208E+03 |
 |     : Iyy : Iyz |                 :    4.398601E+03 :   -1.024638E+03 |
 |     :     : Izz |                 :                 :    8.694460E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.2165E-01, 2.9754E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.219334E+03 :   13.671875E-03 :  915.527344E-06 |
 |     : Iyy : Iyz |                 :    1.454372E+03 :  215.539917E+00 |
 |     :     : Izz |                 :                 :    2.309142E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 16 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.69820E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.69820E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.74460E-07 -2.66645E-07 -1.04268E-06
           6793 -8.42278E-08  3.31533E-07 -1.08282E-07
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.522260E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999207E-03 |     924.833069E-03 |     295.754669E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.478575E+03 :   -3.136745E+03 :   -1.003110E+03 |
 |     : Iyy : Iyz |                 :    4.398555E+03 :   -1.020908E+03 |
 |     :     : Izz |                 :                 :    8.726428E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.2483E-01, 2.9575E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.215047E+03 :    3.906250E-03 :   -1.403809E-03 |
 |     : Iyy : Iyz |                 :    1.459223E+03 :  216.037170E+00 |
 |     :     : Izz |                 :                 :    2.314700E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 17 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.51665E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.51665E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.71822E-07 -2.57145E-07 -1.00540E-06
           6793 -8.22307E-08  3.30015E-07 -9.73751E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.522339E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.996826E-03 |     927.527283E-03 |     294.195679E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.493406E+03 :   -3.145950E+03 : -997.839966E+00 |
 |     : Iyy : Iyz |                 :    4.398415E+03 :   -1.017550E+03 |
 |     :     : Izz |                 :                 :    8.753889E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.2753E-01, 2.9420E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.211393E+03 :  -19.042969E-03 :   -4.760742E-03 |
 |     : Iyy : Iyz |                 :    1.463207E+03 :  216.481628E+00 |
 |     :     : Izz |                 :                 :    2.319495E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 18 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.82272E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.82272E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.69709E-07 -2.49071E-07 -9.73213E-07
           6793 -8.06065E-08  3.28790E-07 -8.74042E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521978E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999023E-03 |     929.854309E-03 |     293.012299E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.506113E+03 :   -3.153585E+03 : -993.750244E+00 |
 |     : Iyy : Iyz |                 :    4.398114E+03 :   -1.014861E+03 |
 |     :     : Izz |                 :                 :    8.776440E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.2985E-01, 2.9301E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.208039E+03 :   -3.173828E-03 :   -5.065918E-03 |
 |     : Iyy : Iyz |                 :    1.466267E+03 :  217.192139E+00 |
 |     :     : Izz |                 :                 :    2.322999E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 19 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.82965E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.82965E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.67915E-07 -2.42067E-07 -9.44957E-07
           6793 -7.92143E-08  3.27740E-07 -7.85177E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521692E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.000061E-03 |     931.884888E-03 |     292.025085E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.517456E+03 :   -3.160267E+03 : -990.333374E+00 |
 |     : Iyy : Iyz |                 :    4.397930E+03 :   -1.012531E+03 |
 |     :     : Izz |                 :                 :    8.796247E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3188E-01, 2.9203E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.205172E+03 :    5.859375E-03 :    2.441406E-03 |
 |     : Iyy : Iyz |                 :    1.468874E+03 :  217.974304E+00 |
 |     :     : Izz |                 :                 :    2.326113E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 20 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -5.06262E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -5.06262E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.66253E-07 -2.35947E-07 -9.20193E-07
           6793 -7.78799E-08  3.26797E-07 -7.06997E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521546E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.997681E-03 |     933.764954E-03 |     291.145111E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.527888E+03 :   -3.166545E+03 : -987.318909E+00 |
 |     : Iyy : Iyz |                 :    4.397670E+03 :   -1.010591E+03 |
 |     :     : Izz |                 :                 :    8.814225E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3376E-01, 2.9115E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.202205E+03 :   -9.277344E-03 :   -2.441406E-03 |
 |     : Iyy : Iyz |                 :    1.471045E+03 :  218.641846E+00 |
 |     :     : Izz |                 :                 :    2.328460E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 21 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -8.90665E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -8.90665E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.64691E-07 -2.30532E-07 -8.98240E-07
           6793 -7.65892E-08  3.25983E-07 -6.37155E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521578E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999512E-03 |     935.425537E-03 |     290.373993E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.537141E+03 :   -3.172197E+03 : -984.713806E+00 |
 |     : Iyy : Iyz |                 :    4.397752E+03 :   -1.008918E+03 |
 |     :     : Izz |                 :                 :    8.830444E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3543E-01, 2.9037E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.199419E+03 :  488.281250E-06 :   -2.990723E-03 |
 |     : Iyy : Iyz |                 :    1.473122E+03 :  219.247314E+00 |
 |     :     : Izz |                 :                 :    2.330584E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 22 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.04468E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.04468E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.63217E-07 -2.25722E-07 -8.78770E-07
           6793 -7.53358E-08  3.25303E-07 -5.74439E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521658E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998169E-03 |     936.883423E-03 |     289.700104E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.545240E+03 :   -3.177200E+03 : -982.444519E+00 |
 |     : Iyy : Iyz |                 :    4.398018E+03 :   -1.007479E+03 |
 |     :     : Izz |                 :                 :    8.844903E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3688E-01, 2.8970E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.196867E+03 :   -7.568359E-03 :   -3.356934E-03 |
 |     : Iyy : Iyz |                 :    1.475112E+03 :  219.767456E+00 |
 |     :     : Izz |                 :                 :    2.332595E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 23 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.44560E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.44560E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.61826E-07 -2.21449E-07 -8.61559E-07
           6793 -7.41176E-08  3.24737E-07 -5.18305E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521705E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999084E-03 |     938.158630E-03 |     289.110321E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.552228E+03 :   -3.181551E+03 : -980.454712E+00 |
 |     : Iyy : Iyz |                 :    4.398310E+03 :   -1.006230E+03 |
 |     :     : Izz |                 :                 :    8.857606E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3816E-01, 2.8911E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.194542E+03 :    3.173828E-03 :   -2.197266E-03 |
 |     : Iyy : Iyz |                 :    1.476911E+03 :  220.198608E+00 |
 |     :     : Izz |                 :                 :    2.334412E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 24 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  3.74811E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  3.74811E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.60527E-07 -2.17672E-07 -8.46391E-07
           6793 -7.29493E-08  3.24276E-07 -4.68086E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521695E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999023E-03 |     939.248474E-03 |     288.603546E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.558117E+03 :   -3.185244E+03 : -978.730164E+00 |
 |     : Iyy : Iyz |                 :    4.398630E+03 :   -1.005134E+03 |
 |     :     : Izz |                 :                 :    8.868572E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.3925E-01, 2.8860E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.192512E+03 :   -1.464844E-03 :    1.464844E-03 |
 |     : Iyy : Iyz |                 :    1.478562E+03 :  220.563782E+00 |
 |     :     : Izz |                 :                 :    2.336142E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 25 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -4.07852E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -4.07852E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.59374E-07 -2.14534E-07 -8.33499E-07
           6793 -7.18806E-08  3.23881E-07 -4.24841E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521489E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001648E-03 |     940.125000E-03 |     288.225342E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.562865E+03 :   -3.188081E+03 : -977.404358E+00 |
 |     : Iyy : Iyz |                 :    4.398816E+03 :   -1.004214E+03 |
 |     :     : Izz |                 :                 :    8.877321E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4012E-01, 2.8823E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.190997E+03 : -976.562500E-06 :    3.540039E-03 |
 |     : Iyy : Iyz |                 :    1.479850E+03 :  220.964539E+00 |
 |     :     : Izz |                 :                 :    2.337723E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 26 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  2.02185E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  2.02185E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.58314E-07 -2.11682E-07 -8.21980E-07
           6793 -7.08845E-08  3.23528E-07 -3.86096E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521583E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998596E-03 |     940.861633E-03 |     287.888367E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.567058E+03 :   -3.190637E+03 : -976.278992E+00 |
 |     : Iyy : Iyz |                 :    4.399315E+03 :   -1.003440E+03 |
 |     :     : Izz |                 :                 :    8.885325E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4086E-01, 2.8789E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.189711E+03 :   -4.882813E-03 :    2.502441E-03 |
 |     : Iyy : Iyz |                 :    1.481187E+03 :  221.290039E+00 |
 |     :     : Izz |                 :                 :    2.339346E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 27 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.31468E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -3.31468E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.57369E-07 -2.09156E-07 -8.11900E-07
           6793 -6.99839E-08  3.23246E-07 -3.51818E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521559E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.996216E-03 |     941.494019E-03 |     287.607056E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.570590E+03 :   -3.192768E+03 : -975.325623E+00 |
 |     : Iyy : Iyz |                 :    4.399705E+03 :   -1.002798E+03 |
 |     :     : Izz |                 :                 :    8.892076E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4149E-01, 2.8761E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.188616E+03 :  -18.066406E-03 :   -6.347656E-03 |
 |     : Iyy : Iyz |                 :    1.482340E+03 :  221.551270E+00 |
 |     :     : Izz |                 :                 :    2.340765E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 28 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.03171E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.03171E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.56536E-07 -2.06935E-07 -8.03115E-07
           6793 -6.91779E-08  3.23023E-07 -3.21674E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521516E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.999451E-03 |     942.029236E-03 |     287.383789E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.573613E+03 :   -3.194557E+03 : -974.554871E+00 |
 |     : Iyy : Iyz |                 :    4.400097E+03 :   -1.002297E+03 |
 |     :     : Izz |                 :                 :    8.897850E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4203E-01, 2.8738E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.187704E+03 :   -9.033203E-03 :    2.258301E-03 |
 |     : Iyy : Iyz |                 :    1.483318E+03 :  221.785950E+00 |
 |     :     : Izz |                 :                 :    2.342021E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 29 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.56177E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.56177E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.55805E-07 -2.04982E-07 -7.95466E-07
           6793 -6.84600E-08  3.22846E-07 -2.95234E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521518E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.000549E-03 |     942.475159E-03 |     287.200806E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.576195E+03 :   -3.196074E+03 : -973.938171E+00 |
 |     : Iyy : Iyz |                 :    4.400489E+03 :   -1.001899E+03 |
 |     :     : Izz |                 :                 :    8.902780E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4248E-01, 2.8720E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.186960E+03 :   -8.300781E-03 :  244.140625E-06 |
 |     : Iyy : Iyz |                 :    1.484177E+03 :  221.983826E+00 |
 |     :     : Izz |                 :                 :    2.343141E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 30 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  2.58282E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  2.58282E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.55164E-07 -2.03273E-07 -7.88820E-07
           6793 -6.78231E-08  3.22704E-07 -2.72131E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521553E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.998596E-03 |     942.847046E-03 |     287.048950E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.578402E+03 :   -3.197354E+03 : -973.429993E+00 |
 |     : Iyy : Iyz |                 :    4.400885E+03 :   -1.001574E+03 |
 |     :     : Izz |                 :                 :    8.907021E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4285E-01, 2.8705E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.186357E+03 :  -10.009766E-03 :   -1.708984E-03 |
 |     : Iyy : Iyz |                 :    1.484958E+03 :  222.153625E+00 |
 |     :     : Izz |                 :                 :    2.344175E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 31 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  5.98632E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  5.98632E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.54605E-07 -2.01784E-07 -7.83048E-07
           6793 -6.72602E-08  3.22585E-07 -2.52030E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521561E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.996887E-03 |     943.161438E-03 |     286.923126E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.580246E+03 :   -3.198424E+03 : -973.005798E+00 |
 |     : Iyy : Iyz |                 :    4.401227E+03 :   -1.001292E+03 |
 |     :     : Izz |                 :                 :    8.910604E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4316E-01, 2.8692E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.185839E+03 :  -16.113281E-03 :   -4.455566E-03 |
 |     : Iyy : Iyz |                 :    1.485633E+03 :  222.309937E+00 |
 |     :     : Izz |                 :                 :    2.345077E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 32 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.05516E-12 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -1.05516E-12  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.54122E-07 -2.00500E-07 -7.78080E-07
           6793 -6.67704E-08  3.22482E-07 -2.34672E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521494E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.005737E-03 |     943.429382E-03 |     286.823914E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.581779E+03 :   -3.199284E+03 : -972.654907E+00 |
 |     : Iyy : Iyz |                 :    4.401513E+03 :   -1.001035E+03 |
 |     :     : Izz |                 :                 :    8.913575E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5001E-01, 9.4343E-01, 2.8682E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.185409E+03 :   23.193359E-03 :    7.019043E-03 |
 |     : Iyy : Iyz |                 :    1.486160E+03 :  222.472900E+00 |
 |     :     : Izz |                 :                 :    2.345799E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 33 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  8.70415E-13 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  8.70415E-13  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.53698E-07 -1.99376E-07 -7.73752E-07
           6793 -6.63354E-08  3.22402E-07 -2.19349E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521594E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     749.997620E-03 |     943.634888E-03 |     286.736237E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.583110E+03 :   -3.200045E+03 : -972.379883E+00 |
 |     : Iyy : Iyz |                 :    4.401856E+03 :   -1.000828E+03 |
 |     :     : Izz |                 :                 :    8.916187E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4363E-01, 2.8674E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.185116E+03 :   -4.882813E-03 :   -4.211426E-03 |
 |     : Iyy : Iyz |                 :    1.486720E+03 :  222.599304E+00 |
 |     :     : Izz |                 :                 :    2.346568E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 34 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  6.35936E-13 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  6.35936E-13  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.53334E-07 -1.98413E-07 -7.70036E-07
           6793 -6.59592E-08  3.22336E-07 -2.06056E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521520E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.001587E-03 |     943.817749E-03 |     286.672577E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.584157E+03 :   -3.200621E+03 : -972.146606E+00 |
 |     : Iyy : Iyz |                 :    4.402066E+03 :   -1.000626E+03 |
 |     :     : Izz |                 :                 :    8.918216E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4382E-01, 2.8667E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.184840E+03 :    3.662109E-03 :    2.258301E-03 |
 |     : Iyy : Iyz |                 :    1.487116E+03 :  222.746094E+00 |
 |     :     : Izz |                 :                 :    2.347117E+03 |
 +-----------------+-----------------------------------------------------+
  
 *C* 366/0829 Sensitivity load already reduced Component MOUNTING in situation
              STATIC
  
 --- Task Loop: 35 ---
  
  
  
 Sum of applied loads (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ========================================================================================================
  
 > Summary for all nodes in component system (Table SUMLOAD.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1  0.00000E+00  1.00000E+03 -5.00000E+02 -8.00000E+02  7.50000E+02  7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Sum of reaction forces (Ref.Point: 0.00E+00/ 0.00E+00/ 0.00E+00) in situation STATIC of component MOUNTING
 ==========================================================================================================
  
 > Summary for all nodes in component system (Table SUMREAK.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -2.56684E-11 -1.00000E+03  5.00000E+02  8.00000E+02 -7.50000E+02 -7.50000E+02
 ---------------------------------------------------------------------------------------------
  
  
  
 Residuum of LOAD-REAK summaries in situation STATIC of component MOUNTING
 =========================================================================
  
 > Summary for all nodes in component system (Table ?RESI.DISP)
 ---------------------------------------------------------------------------------------------
   Pattern-ID        Fu           Fv           Fw         Mphiu        Mphiv        Mphiw
 ---------------------------------------------------------------------------------------------
              1 -2.56684E-11  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00  0.00000E+00
 ---------------------------------------------------------------------------------------------
  
  
  
 Item displacement for active nodal point set LOAD_NODES in situation STATIC of component MOUNTING
 =================================================================================================
  
 > Nodal point displacements in component system (Book USR.DISP)
 ------------------------------------------------------
  Load-Pattern       1            1            1
      Nodes          u            v            w
 ------------------------------------------------------
           6783 -1.53141E-07 -1.97908E-07 -7.68102E-07
           6793 -6.57581E-08  3.22310E-07 -1.99022E-08
 ------------------------------------------------------
  
  
 Element mass information of structural mass properties in situation STATIC of component MOUNTING
 ================================================================================================
  
 > Element set ELEMDISP with 6000 elements
 +--------------------+--------------------+
 |        Type        |        Mass        |
 |--------------------+--------------------|
 |     Consistent     |       4.521543E+03 |
 +--------------------+--------------------+
  
 > Center of gravity
 +--------------------+--------------------+--------------------+
 |        CGx         |        CGy         |        CGz         |
 |--------------------+--------------------+--------------------|
 |     750.003479E-03 |     943.909729E-03 |     286.637360E-03 |
 +--------------------+--------------------+--------------------+
  
  
 > Moments of inertia in component system
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    5.584745E+03 :   -3.200958E+03 : -972.030334E+00 |
 |     : Iyy : Iyz |                 :    4.402234E+03 :   -1.000540E+03 |
 |     :     : Izz |                 :                 :    8.919409E+03 |
 +-----------------+-----------------------------------------------------+
  
  
 > Moments of inertia related to center of gravity: 7.5000E-01, 9.4391E-01, 2.8664E-01
 +-----------------+-----------------------------------------------------+
 | Ixx : Ixy : Ixz |    1.184713E+03 :    2.197266E-03 :    6.347656E-03 |
 |     : Iyy : Iyz |                 :    1.487348E+03 :  222.807617E+00 |
 |     :     : Izz |                 :                 :    2.347480E+03 |
 +-----------------+-----------------------------------------------------+
  
 Convergence information for optimization in situation TOPO of component MOUNTING
 ================================================================================
  
 > Convergence summary for METHOD = ACP
 +-----------+-------------------------------+
 |   Count   |             Type              |
 |-----------+-------------------------------|
 |        34 | Iterations                    |
 |      9601 | Design variables              |
 |         0 | Dependent design variables    |
 |         1 | Current number of constraints |
 |         2 | Total number of constraints   |
 +-----------+-------------------------------+
  
 > Convergence Parameters
 +--------------------+---------------------+---------------------+---------------------+
 |        Type        |        Value        | Max.relative Change |        Limit        |
 |--------------------+---------------------+---------------------+---------------------|
 | Objective Function |       353.18054E-06 |         1.40369E-03 |         5.00000E-03 |
 | Constraints        |         0.00000E+00 |                 --- |        20.00000E-03 |
 +--------------------+---------------------+---------------------+---------------------+
  
         PERMAS run ended without errors (42 Comments)
         There are 3 Warning Messages, please check
         -------------------------------------------------------------------
