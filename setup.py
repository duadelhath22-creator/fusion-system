from setuptools import find_packages, setup

package_name = 'fusion_system'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='duadelhath',
    maintainer_email='duadelhath22@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
         'imu = fusion_system.imu_sensor_node:main',
            'lidar = fusion_system.lidar_sensor_node:main',
            'hub = fusion_system.sensor_fusion_hub:main'
        ],
    },
)
