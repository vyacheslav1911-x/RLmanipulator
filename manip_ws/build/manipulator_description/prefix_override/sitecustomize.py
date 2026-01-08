import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/viacheslav/Desktop/manip_ws/install/manipulator_description'
