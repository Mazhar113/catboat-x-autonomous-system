from setuptools import setup

package_name = 'catboat_camera_inference'

setup(
    name=package_name,
    version='0.1.0',
    packages=[],
    py_modules=[
        'camera_inference',
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mazhar Ali',
    maintainer_email='mazhara94@yahoo.com',
    description='Camera inference nodes for Catboat-X',
    license='MIT',
    entry_points={
        'console_scripts': [
            'camera_inference = camera_inference:main',
        ],
    },
)
