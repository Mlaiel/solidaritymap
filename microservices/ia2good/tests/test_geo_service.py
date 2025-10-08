"""Tests for geolocation service"""
import pytest
import math

from microservices.ia2good.services.geo_service import GeoService


class TestGeoService:
    """Test suite for GeoService"""
    
    def test_calculate_distance_same_point(self):
        """Test distance calculation for same point"""
        distance = GeoService.calculate_distance_km(
            48.8566, 2.3522,  # Paris
            48.8566, 2.3522   # Paris (same)
        )
        
        assert distance < 0.01, f"Expected ~0 km, got {distance}"
    
    def test_calculate_distance_paris_london(self):
        """Test distance calculation Paris to London"""
        # Paris coordinates
        paris_lat, paris_lon = 48.8566, 2.3522
        # London coordinates
        london_lat, london_lon = 51.5074, -0.1278
        
        distance = GeoService.calculate_distance_km(
            paris_lat, paris_lon,
            london_lat, london_lon
        )
        
        # Actual distance is approximately 344 km
        assert 340 <= distance <= 350, f"Expected ~344 km, got {distance}"
    
    def test_calculate_distance_paris_marseille(self):
        """Test distance calculation Paris to Marseille"""
        # Paris coordinates
        paris_lat, paris_lon = 48.8566, 2.3522
        # Marseille coordinates
        marseille_lat, marseille_lon = 43.2965, 5.3698
        
        distance = GeoService.calculate_distance_km(
            paris_lat, paris_lon,
            marseille_lat, marseille_lon
        )
        
        # Actual distance is approximately 660 km
        assert 650 <= distance <= 680, f"Expected ~660 km, got {distance}"
    
    def test_calculate_distance_symmetric(self):
        """Test that distance calculation is symmetric"""
        lat1, lon1 = 48.8566, 2.3522  # Paris
        lat2, lon2 = 51.5074, -0.1278  # London
        
        distance1 = GeoService.calculate_distance_km(lat1, lon1, lat2, lon2)
        distance2 = GeoService.calculate_distance_km(lat2, lon2, lat1, lon1)
        
        assert abs(distance1 - distance2) < 0.001, "Distance should be symmetric"
    
    def test_is_within_radius_true(self):
        """Test point is within radius"""
        # Paris center
        center_lat, center_lon = 48.8566, 2.3522
        # Point 5 km away
        point_lat, point_lon = 48.9066, 2.3522  # Approximately 5.5 km north
        
        is_within = GeoService.is_within_radius(
            center_lat, center_lon,
            point_lat, point_lon,
            radius_km=10.0
        )
        
        assert is_within is True
    
    def test_is_within_radius_false(self):
        """Test point is not within radius"""
        # Paris center
        center_lat, center_lon = 48.8566, 2.3522
        # London
        point_lat, point_lon = 51.5074, -0.1278
        
        is_within = GeoService.is_within_radius(
            center_lat, center_lon,
            point_lat, point_lon,
            radius_km=10.0
        )
        
        assert is_within is False
    
    def test_is_within_radius_edge(self):
        """Test point close to radius edge"""
        center_lat, center_lon = 48.8566, 2.3522
        
        # Calculate a point approximately 4.9 km away (just within radius)
        # Using approximation: 1 degree latitude ≈ 111 km
        km_per_degree = 111.0
        delta_lat = 4.9 / km_per_degree  # Slightly less than 5km
        point_lat = center_lat + delta_lat
        point_lon = center_lon
        
        is_within = GeoService.is_within_radius(
            center_lat, center_lon,
            point_lat, point_lon,
            radius_km=5.0
        )
        
        # Should be within the radius (4.9km < 5km)
        assert is_within is True
    
    def test_get_bounding_box(self):
        """Test bounding box calculation"""
        lat, lon = 48.8566, 2.3522
        radius_km = 10.0
        
        min_lat, min_lon, max_lat, max_lon = GeoService.get_bounding_box(
            lat, lon, radius_km
        )
        
        # Check that center is within the box
        assert min_lat < lat < max_lat
        assert min_lon < lon < max_lon
        
        # Check box is roughly correct size
        # Box should be approximately 20km x 20km
        lat_range = max_lat - min_lat
        lon_range = max_lon - min_lon
        
        # Latitude range should be about 0.18 degrees (20km / 111km per degree)
        assert 0.15 < lat_range < 0.25
    
    def test_format_location_point(self):
        """Test formatting location as PostGIS POINT"""
        lat, lon = 48.8566, 2.3522
        
        point_str = GeoService.format_location_point(lat, lon)
        
        assert point_str == "POINT(2.3522 48.8566)"
        assert "POINT(" in point_str
        assert ")" in point_str
    
    def test_parse_location_point(self):
        """Test parsing PostGIS POINT string"""
        point_str = "POINT(2.3522 48.8566)"
        
        result = GeoService.parse_location_point(point_str)
        
        assert result is not None
        lat, lon = result
        assert abs(lat - 48.8566) < 0.0001
        assert abs(lon - 2.3522) < 0.0001
    
    def test_parse_location_point_invalid(self):
        """Test parsing invalid POINT string"""
        point_str = "INVALID STRING"
        
        result = GeoService.parse_location_point(point_str)
        
        assert result is None
    
    def test_format_and_parse_roundtrip(self):
        """Test formatting and parsing round-trip"""
        original_lat, original_lon = 48.8566, 2.3522
        
        # Format to string
        point_str = GeoService.format_location_point(original_lat, original_lon)
        
        # Parse back
        result = GeoService.parse_location_point(point_str)
        
        assert result is not None
        parsed_lat, parsed_lon = result
        
        # Should match original
        assert abs(parsed_lat - original_lat) < 0.0001
        assert abs(parsed_lon - original_lon) < 0.0001


class TestGeoServiceEdgeCases:
    """Test edge cases and special scenarios"""
    
    def test_distance_at_equator(self):
        """Test distance calculation at equator"""
        distance = GeoService.calculate_distance_km(
            0, 0,      # Equator, Prime Meridian
            0, 1       # 1 degree east
        )
        
        # At equator, 1 degree longitude ≈ 111 km
        assert 110 <= distance <= 112
    
    def test_distance_at_pole(self):
        """Test distance calculation near pole"""
        distance = GeoService.calculate_distance_km(
            89, 0,     # Near North Pole
            89, 180    # Opposite side, near pole
        )
        
        # At high latitudes, longitude matters less
        assert distance < 300  # Should be relatively small
    
    def test_negative_coordinates(self):
        """Test with negative coordinates (Southern/Western hemispheres)"""
        # Sydney, Australia
        sydney_lat, sydney_lon = -33.8688, 151.2093
        # São Paulo, Brazil
        sao_paulo_lat, sao_paulo_lon = -23.5505, -46.6333
        
        distance = GeoService.calculate_distance_km(
            sydney_lat, sydney_lon,
            sao_paulo_lat, sao_paulo_lon
        )
        
        # Should be a large distance (over 12,000 km)
        assert distance > 10000
    
    def test_zero_radius(self):
        """Test with zero radius"""
        is_within = GeoService.is_within_radius(
            48.8566, 2.3522,
            48.8566, 2.3522,
            radius_km=0.0
        )
        
        # Same point should be within zero radius
        assert is_within is True
    
    def test_large_radius(self):
        """Test with very large radius"""
        # Paris to Tokyo
        is_within = GeoService.is_within_radius(
            48.8566, 2.3522,    # Paris
            35.6762, 139.6503,  # Tokyo
            radius_km=20000.0   # 20,000 km
        )
        
        # Tokyo should be within 20,000 km of Paris
        assert is_within is True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
