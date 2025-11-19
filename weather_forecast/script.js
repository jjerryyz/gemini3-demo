const container = document.querySelector('.container');
const search = document.querySelector('.search-box button');
const weatherBox = document.querySelector('.weather-box');
const weatherDetails = document.querySelector('.weather-details');
const error404 = document.querySelector('.error-message');

search.addEventListener('click', () => {
    const city = document.querySelector('.search-box input').value;

    if (city === '') return;

    // First, use Geocoding API to get coordinates
    fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${city}&count=1&language=zh&format=json`)
        .then(response => response.json())
        .then(geoData => {
            if (!geoData.results || geoData.results.length === 0) {
                container.style.height = '400px';
                weatherBox.style.display = 'none';
                weatherDetails.style.display = 'none';
                error404.style.display = 'block';
                return;
            }

            error404.style.display = 'none';
            error404.classList.remove('fadeIn');

            const { latitude, longitude, name } = geoData.results[0];

            // Now fetch weather data
            fetch(`https://api.open-meteo.com/v1/forecast?latitude=${latitude}&longitude=${longitude}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&wind_speed_unit=kmh`)
                .then(response => response.json())
                .then(data => {
                    if (data.error) {
                        throw new Error(data.reason);
                    }

                    const current = data.current;
                    
                    const image = document.querySelector('.weather-box img');
                    const temperature = document.querySelector('.weather-box .temperature');
                    const description = document.querySelector('.weather-box .description');
                    const humidity = document.querySelector('.weather-details .humidity span');
                    const wind = document.querySelector('.weather-details .wind span');

                    // Map WMO codes to images and descriptions
                    // Codes: https://open-meteo.com/en/docs
                    const wmoCode = current.weather_code;
                    let weatherDesc = '';
                    let iconSrc = '';

                    // Simplified mapping
                    if (wmoCode === 0) {
                        iconSrc = 'https://openweathermap.org/img/wn/01d@4x.png';
                        weatherDesc = '晴朗';
                    } else if (wmoCode >= 1 && wmoCode <= 3) {
                        iconSrc = 'https://openweathermap.org/img/wn/02d@4x.png';
                        weatherDesc = '多云';
                    } else if (wmoCode >= 45 && wmoCode <= 48) {
                        iconSrc = 'https://openweathermap.org/img/wn/50d@4x.png';
                        weatherDesc = '有雾';
                    } else if (wmoCode >= 51 && wmoCode <= 55) {
                        iconSrc = 'https://openweathermap.org/img/wn/09d@4x.png';
                        weatherDesc = '毛毛雨';
                    } else if (wmoCode >= 61 && wmoCode <= 67) {
                        iconSrc = 'https://openweathermap.org/img/wn/10d@4x.png';
                        weatherDesc = '下雨';
                    } else if (wmoCode >= 71 && wmoCode <= 77) {
                        iconSrc = 'https://openweathermap.org/img/wn/13d@4x.png';
                        weatherDesc = '下雪';
                    } else if (wmoCode >= 80 && wmoCode <= 82) {
                        iconSrc = 'https://openweathermap.org/img/wn/09d@4x.png';
                        weatherDesc = '阵雨';
                    } else if (wmoCode >= 95 && wmoCode <= 99) {
                        iconSrc = 'https://openweathermap.org/img/wn/11d@4x.png';
                        weatherDesc = '雷雨';
                    } else {
                        iconSrc = 'https://openweathermap.org/img/wn/02d@4x.png';
                        weatherDesc = '未知';
                    }

                    image.src = iconSrc;
                    temperature.innerHTML = `${Math.round(current.temperature_2m)}<span>°C</span>`;
                    description.innerHTML = weatherDesc;
                    humidity.innerHTML = `${current.relative_humidity_2m}%`;
                    wind.innerHTML = `${current.wind_speed_10m} km/h`;

                    weatherBox.style.display = '';
                    weatherDetails.style.display = '';
                    weatherBox.classList.add('fadeIn');
                    weatherDetails.classList.add('fadeIn');
                    container.style.height = '590px';
                });
        });
});


