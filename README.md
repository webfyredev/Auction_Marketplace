A Django REST Framework backend for an online auction marketplace.
Built as part of the Stashorra Backend Engineering Assessment.

## Features
- JWT Authentication
- User Registration
- Login & Logout
- Auction CRUD
- Bid Placement
- Bid History
- Auction Completion
- Winner Determination
- Admin Privileges
- Object-Level Permissions

## Tech Stacks
- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular

## Project Structure
accounts/
auctions/
bids/
config/

## User -> Auction -> Bid
- One User owns many Auctions
- One Auction has many Bids
- One Bid belongs to one Auction

## API Endpoints
POST	/api/auth/register/	Register
POST	/api/auth/login/	Login
POST	/api/auth/logout/	Logout
GET	/api/auctions/	List Auctions
POST	/api/auctions/	Create Auction
GET	/api/auctions/{id}/	Auction Detail
PATCH	/api/auctions/{id}/	Update Auction
DELETE	/api/auctions/{id}/	Delete Auction
POST	/api/auctions/{id}/bid/	Place Bid
GET	/api/auctions/{id}/history/	Bid History

## Assumptions I Made 
Only authenticated users can create auctions.
Auction owners cannot bid on their own auctions.
The highest valid bid wins.
Expired auctions cannot receive new bids.
Auction completion is handled lazily when an auction is accessed (for this assessment).

## If Given Another Week
  Given additional development time, I would extend the project with the following features:
  
 1. Email Notifications
  I would implement automated email notifications to inform users when:
  Their auction receives a new bid.
  They are outbid by another user.
  Their auction has ended.
  They win an auction.

2. Image Uploads for Auctions
   I would allow users to upload images for auction listings to provide better product visibility and
   improve the user experience.
   
