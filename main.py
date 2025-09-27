import sys, getopt, os, wave

HEADERSIZE = 44
HEADERALLEXT = 3 * HEADERSIZE
BITSCOUNT = 8
SIZEBYTESNUM = 4

def is_file(fpath):
   return bool(os.path.exists(fpath) and os.path.isfile(fpath))

def is_wave(fpath):
   #with wave.open(fpath, 'rb') as wavfile:
   #   sample_freq_1 = wavfile.getframerate()
   #   print(sample_freq_1)

   try:
      wavObj = wave.open(fpath, 'rb')
      sample_freq = wavObj.getframerate()
      print(sample_freq)
      n_samples = wavObj.getnframes()
      print(n_samples)
      t_audio = n_samples/sample_freq
      print(t_audio)
      n_channels = wavObj.getnchannels()
      print(n_channels)
      signal_wave = wavObj.readframes(n_samples)
      #print(signal_wave)
      wavObj.close()
   except Exception as inst:
      print(type(inst))
      print(inst.args)
      print(inst)  
      print ('Bad .wav file format')
      sys.exit(5)
   finally:
      print ('.wav checked')

   return True

def main(argv):
   inputfile = ''
   outputfile = ''
   container = ''
   resulted = ''
   datafile = ''
   encrypt = 0
   is_encrypt = True

   try:
      opts, args = getopt.getopt(argv,"h:i:o:d:m:",["ifile=","ofile=","dfile=","mset="])
   except getopt.GetoptError:
      print ('test.py -i <inputfile> -o <outputfile> -d <datafile> -m <mode:0-1>')
      sys.exit(2)
   for opt, arg in opts:
      if opt == '-h':
         print ('test.py -i <inputfile> -o <outputfile> -d <datafile>')
         sys.exit()
      elif opt in ("-i", "--ifile"):
         inputfile = arg
      elif opt in ("-o", "--ofile"):
         outputfile = arg
      elif opt in ("-d", "--dfile"):
         datafile = arg
      elif opt in ("-m", "--mset"):
         encrypt = arg
   print ('Input file is  : ', inputfile)
   print ('Output file is : ', outputfile)
   print ('Data file is : ', datafile)
   print ('Encrypt is : ', encrypt)
   
   if encrypt != 0 and encrypt != 1:
      print ('Bad encrypt mode : ', encrypt)
      sys.exit(3)
   if encrypt == 1:
      is_encrypt = True
   else
      is_encrypt = False

   for opt, arg in opts:
      if not is_file(arg):
         if opt in ("-o", "--ofile"):
            continue
         if opt in ("-m", "--mset"):
            continue
         print ('File is not existed : ', arg)
         sys.exit(3)
   
   if is_file(outputfile):
      print ('File is existed (but should not) : ', outputfile)
      sys.exit(3)
   if outputfile == inputfile:
      print ('outputfile == inputfile')
      sys.exit(3)
   if outputfile == datafile:
      print ('outputfile == datafile')
      sys.exit(3)
   if inputfile == datafile:
      print ('inputfile == datafile')
      sys.exit(3)

   if not is_wave(inputfile):
      print ('File is not wave')
      sys.exit(3)

   wavsize = os.path.getsize(inputfile)
   print("In Size is   :", wavsize, "bytes")
   datasize = os.path.getsize(datafile)
   print("Data Size is :", datasize, "bytes")

   minneededsize = datasize * BITSCOUNT + HEADERALLEXT + SIZEBYTESNUM
   print("Min Needed Size is :", minneededsize, "bytes")
   if wavsize <= minneededsize:
      print ('Too small .wav file')
      sys.exit(3)

if __name__ == "__main__":
   main(sys.argv[1:])
