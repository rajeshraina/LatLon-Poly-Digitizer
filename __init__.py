def classFactory(iface):
  """Load LatLongDigitizer class from file main_plugin.py.
  
  :param iface: A QGIS interface instance.
  :type iface: QgsInterface
  """
  
  # Import your main plugin class
  from .lat_long_digitizer import LatLongDigitizer
  
  # Return an instance of your main plugin class
  return LatLongDigitizer(iface)
