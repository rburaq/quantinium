import pytest
from dash.testing.composite import DashComposite
from dash_visualizer import app

def test_header_exists(dash_duo):
    """Test 1: The header is present"""
    dash_duo.start_server(app)
    # The header defined in our Dash app is an H1
    header = dash_duo.find_element("h1")
    assert header.text == "Soul Foods: Pink Morsel Sales Performance"

def test_visualization_exists(dash_duo):
    """Test 2: The visualization is present"""
    dash_duo.start_server(app)
    # The graph has the id 'sales-graph'
    graph = dash_duo.find_element("#sales-graph")
    assert graph is not None

def test_region_picker_exists(dash_duo):
    """Test 3: The region picker is present"""
    dash_duo.start_server(app)
    # The dropdown has the id 'region-dropdown'
    picker = dash_duo.find_element("#region-dropdown")
    assert picker is not None
