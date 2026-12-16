const API_BASE_URL = 'http://127.0.0.1:5000/api/v1';

document.addEventListener('DOMContentLoaded', () => {
    // Task 2: Login Form (login.html)
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', async (event) => {
            event.preventDefault();

            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;

            await loginUser(email, password);
        });
    }

    // Task 3: Index Page (index.html)
    const placesList = document.getElementById('places-list');
    if (placesList) {
        checkAuthentication(false);

        const priceFilter = document.getElementById('price-filter');
        if (priceFilter) {
            populatePriceFilter(priceFilter);
            priceFilter.addEventListener('change', (event) => {
                filterPlaces(event.target.value);
            });
        }
    }

    // Task 4: Place Details Page (place.html)
    const placeDetailsSection = document.getElementById('place-details');
    if (placeDetailsSection) {
        const placeId = getPlaceIdFromURL();
        const token = checkAuthentication(false);

        if (placeId) {
            fetchPlaceDetails(token, placeId);
        } else {
            placeDetailsSection.innerHTML = '<p>No place ID specified in URL.</p>';
        }
    }

    // Task 5: Add Review Form (add_review.html & place.html)
    const reviewForm = document.getElementById('review-form');
    if (reviewForm) {
        const isStandaloneAddReviewPage = !placeDetailsSection;
        const token = checkAuthentication(isStandaloneAddReviewPage);
        const placeId = getPlaceIdFromURL();

        reviewForm.addEventListener('submit', async (event) => {
            event.preventDefault();

            const reviewInput = document.getElementById('review') || document.getElementById('review-text');
            const ratingInput = document.getElementById('rating');

            const reviewText = reviewInput ? reviewInput.value.trim() : '';
            const rating = ratingInput ? parseInt(ratingInput.value, 10) : 5;

            if (!placeId) {
                alert('Missing place ID in URL.');
                return;
            }

            await submitReview(token, placeId, reviewText, rating, reviewForm);
        });
    }
});

// Helper: Retrieve a cookie value by name
function getCookie(name) {
    const cookieString = `; ${document.cookie}`;
    const parts = cookieString.split(`; ${name}=`);
    if (parts.length === 2) {
        return parts.pop().split(';').shift();
    }
    return null;
}

// Helper: Extract place ID from URL query string (?id=...)
function getPlaceIdFromURL() {
    const params = new URLSearchParams(window.location.search);
    return params.get('id');
}

// Task 2: Authenticate user and store JWT in cookie
async function loginUser(email, password) {
    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });

        if (response.ok) {
            const data = await response.json();
            document.cookie = `token=${data.access_token}; path=/`;
            window.location.href = 'index.html';
        } else {
            const errorData = await response.json().catch(() => null);
            const message = errorData?.error || errorData?.message || response.statusText;
            alert('Login failed: ' + message);
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('Unable to connect to the server.');
    }
}

// Tasks 3, 4 & 5: Check authentication status, toggle UI, or redirect if required
function checkAuthentication(redirectIfUnauthenticated = false) {
    const token = getCookie('token');

    if (!token && redirectIfUnauthenticated) {
        window.location.href = 'index.html';
        return null;
    }

    const loginLink = document.getElementById('login-link');
    if (loginLink) {
        loginLink.style.display = token ? 'none' : 'block';
    }

    const addReviewSection = document.getElementById('add-review');
    if (addReviewSection) {
        addReviewSection.style.display = token ? 'block' : 'none';
    }

    if (document.getElementById('places-list')) {
        fetchPlaces(token);
    }

    return token;
}

// Task 3: Fetch list of places from API
async function fetchPlaces(token) {
    try {
        const headers = {
            'Content-Type': 'application/json'
        };
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }

        const response = await fetch(`${API_BASE_URL}/places/`, {
            method: 'GET',
            headers: headers
        });

        if (response.ok) {
            const places = await response.json();
            displayPlaces(places);
        } else {
            console.error('Failed to fetch places:', response.status, response.statusText);
        }
    } catch (error) {
        console.error('Error fetching places:', error);
    }
}

// Task 3: Render place cards into #places-list
function displayPlaces(places) {
    const placesList = document.getElementById('places-list');
    placesList.innerHTML = '';

    places.forEach((place) => {
        const price = place.price ?? place.price_by_night ?? 0;
        const placeElement = document.createElement('div');
        placeElement.className = 'place-card';
        placeElement.dataset.price = price;

        placeElement.innerHTML = `
            <h2>${place.title || place.name}</h2>
            <p>Price per night: $${price}</p>
            <a href="place.html?id=${place.id}" class="details-button">View Details</a>
        `;

        placesList.appendChild(placeElement);
    });
}

// Task 3: Ensure price filter dropdown contains 10, 50, 100, and All
function populatePriceFilter(selectElement) {
    if (selectElement.options.length === 0) {
        const options = [
            { value: 'all', text: 'All' },
            { value: '10', text: '10' },
            { value: '50', text: '50' },
            { value: '100', text: '100' }
        ];
        options.forEach((opt) => {
            const option = document.createElement('option');
            option.value = opt.value;
            option.textContent = opt.text;
            selectElement.appendChild(option);
        });
    }
}

// Task 3: Filter displayed place cards by max price
function filterPlaces(selectedPrice) {
    const placeCards = document.querySelectorAll('.place-card');

    placeCards.forEach((card) => {
        const price = parseFloat(card.dataset.price);
        if (selectedPrice === 'all' || price <= parseFloat(selectedPrice)) {
            card.style.display = 'flex';
        } else {
            card.style.display = 'none';
        }
    });
}

// Task 4: Fetch single place details by ID
async function fetchPlaceDetails(token, placeId) {
    try {
        const headers = {
            'Content-Type': 'application/json'
        };
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }

        const response = await fetch(`${API_BASE_URL}/places/${placeId}`, {
            method: 'GET',
            headers: headers
        });

        if (response.ok) {
            const place = await response.json();
            displayPlaceDetails(place);
        } else {
            console.error('Failed to fetch place details:', response.status, response.statusText);
        }
    } catch (error) {
        console.error('Error fetching place details:', error);
    }
}

// Task 4: Render place details and reviews into place.html
function displayPlaceDetails(place) {
    const placeDetailsSection = document.getElementById('place-details');
    placeDetailsSection.innerHTML = '';

    const title = place.title || place.name || 'Unnamed Place';
    const price = place.price ?? place.price_by_night ?? 0;
    const description = place.description || 'No description provided.';

    let hostName = 'Unknown Host';
    if (place.owner) {
        hostName = `${place.owner.first_name || ''} ${place.owner.last_name || ''}`.trim() || place.owner.email || hostName;
    } else if (place.owner_id) {
        hostName = place.owner_id;
    }

    let amenitiesText = 'None listed';
    if (Array.isArray(place.amenities) && place.amenities.length > 0) {
        amenitiesText = place.amenities
            .map((amenity) => (typeof amenity === 'string' ? amenity : amenity.name))
            .join(', ');
    }

    const heading = document.createElement('h1');
    heading.textContent = title;

    const infoDiv = document.createElement('div');
    infoDiv.className = 'place-info';
    infoDiv.innerHTML = `
        <p><strong>Host:</strong> ${hostName}</p>
        <p><strong>Price per night:</strong> $${price}</p>
        <p><strong>Description:</strong> ${description}</p>
        <p><strong>Amenities:</strong> ${amenitiesText}</p>
    `;

    placeDetailsSection.appendChild(heading);
    placeDetailsSection.appendChild(infoDiv);

    const reviewsSection = document.getElementById('reviews');
    if (reviewsSection) {
        reviewsSection.innerHTML = '<h2>Reviews</h2>';
        const reviews = place.reviews || [];

        if (reviews.length === 0) {
            const noReviews = document.createElement('p');
            noReviews.textContent = 'No reviews yet for this place.';
            reviewsSection.appendChild(noReviews);
        } else {
            reviews.forEach((review) => {
                const reviewCard = document.createElement('div');
                reviewCard.className = 'review-card';

                const reviewer = review.user
                    ? `${review.user.first_name || ''} ${review.user.last_name || ''}`.trim()
                    : (review.user_name || 'Guest');
                const rating = Math.max(0, Math.min(5, Number(review.rating) || 0));
                const stars = '★'.repeat(rating) + '☆'.repeat(5 - rating);

                reviewCard.innerHTML = `
                    <p><strong>${reviewer}:</strong></p>
                    <p>${review.text || review.comment || ''}</p>
                    <p>Rating: ${stars}</p>
                `;

                reviewsSection.appendChild(reviewCard);
            });
        }
    }
}

// Task 5: Submit a new review to the API
async function submitReview(token, placeId, reviewText, rating, reviewForm) {
    try {
        const response = await fetch(`${API_BASE_URL}/reviews/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
                text: reviewText,
                rating: rating,
                place_id: placeId
            })
        });

        await handleResponse(response, reviewForm, token, placeId);
    } catch (error) {
        console.error('Error submitting review:', error);
        alert('An error occurred while submitting your review.');
    }
}

// Task 5: Handle review submission API response
async function handleResponse(response, reviewForm, token, placeId) {
    if (response.ok) {
        alert('Review submitted successfully!');
        if (reviewForm) {
            reviewForm.reset();
        }
        // If submitted from place.html, reload place details so the new review appears immediately
        if (document.getElementById('place-details') && placeId) {
            await fetchPlaceDetails(token, placeId);
        }
    } else {
        const errorData = await response.json().catch(() => null);
        const message = errorData?.error || errorData?.message || response.statusText;
        alert('Failed to submit review: ' + message);
    }
}
