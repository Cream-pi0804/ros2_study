import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ni/chapt3/topic_practice_ws/install/ststus_publish'
