import imageio.v3 as iio

filenames = ['/Users/nysagirish/Desktop/making_gif/team-pic1.png','/Users/nysagirish/Desktop/making_gif/team-pic2.png']
images=[]

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('/Users/nysagirish/Desktop/making_gif/team.gif',images, duration = 500, loop=0)
