# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class Video(Base):
    """description: A class representing video details including title, duration, creation date, user, and category."""
    __tablename__ = 'video'
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    duration = Column(Integer)
    creation_date = Column(Date)
    user_id = Column(Integer, ForeignKey('user.id'))
    category_id = Column(Integer, ForeignKey('category.id'))

class User(Base):
    """description: A class representing user details, including username, email, and signup date."""
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String)
    email = Column(String)
    signup_date = Column(Date)

class Category(Base):
    """description: A class representing a category, including name and description."""
    __tablename__ = 'category'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String)

class Tag(Base):
    """description: A class representing tags that can be associated with videos."""
    __tablename__ = 'tag'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)

class VideoTag(Base):
    """description: A class representing the association between videos and tags."""
    __tablename__ = 'video_tag'
    id = Column(Integer, primary_key=True, autoincrement=True)
    video_id = Column(Integer, ForeignKey('video.id'))
    tag_id = Column(Integer, ForeignKey('tag.id'))

class Comment(Base):
    """description: A class representing user comments on videos."""
    __tablename__ = 'comment'
    id = Column(Integer, primary_key=True, autoincrement=True)
    content = Column(String)
    timestamp = Column(DateTime)
    user_id = Column(Integer, ForeignKey('user.id'))
    video_id = Column(Integer, ForeignKey('video.id'))

class Playlist(Base):
    """description: A class representing user-created playlists."""
    __tablename__ = 'playlist'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    creation_date = Column(Date)
    user_id = Column(Integer, ForeignKey('user.id'))

class PlaylistVideo(Base):
    """description: A class representing the association of videos within playlists."""
    __tablename__ = 'playlist_video'
    id = Column(Integer, primary_key=True, autoincrement=True)
    playlist_id = Column(Integer, ForeignKey('playlist.id'))
    video_id = Column(Integer, ForeignKey('video.id'))

class Reaction(Base):
    """description: A class representing user reactions to videos (like, dislike)."""
    __tablename__ = 'reaction'
    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String)
    timestamp = Column(DateTime)
    user_id = Column(Integer, ForeignKey('user.id'))
    video_id = Column(Integer, ForeignKey('video.id'))

class Subscription(Base):
    """description: A class representing the relationship wherein users subscribe to other users."""
    __tablename__ = 'subscription'
    id = Column(Integer, primary_key=True, autoincrement=True)
    subscriber_id = Column(Integer, ForeignKey('user.id'))
    subscribed_to_id = Column(Integer, ForeignKey('user.id'))
    subscribe_date = Column(Date)

class Resolution(Base):
    """description: A class representing available resolutions for a video."""
    __tablename__ = 'resolution'
    id = Column(Integer, primary_key=True, autoincrement=True)
    video_id = Column(Integer, ForeignKey('video.id'))
    quality = Column(String)

class History(Base):
    """description: A class representing the watch history of users."""
    __tablename__ = 'history'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('user.id'))
    video_id = Column(Integer, ForeignKey('video.id'))
    last_watched = Column(DateTime)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    video_row_1 = Video(id=1, title="AI Basics", duration=300, creation_date=date(2023, 1, 10), user_id=1, category_id=1)
    video_row_2 = Video(id=2, title="Deep Learning", duration=500, creation_date=date(2023, 2, 15), user_id=2, category_id=2)
    video_row_3 = Video(id=3, title="Python Tutorial", duration=200, creation_date=date(2023, 3, 20), user_id=1, category_id=3)
    video_row_4 = Video(id=4, title="Machine Learning", duration=450, creation_date=date(2023, 4, 10), user_id=3, category_id=1)
    user_row_1 = User(id=1, username="alice", email="alice@example.com", signup_date=date(2023, 1, 1))
    user_row_2 = User(id=2, username="bob", email="bob@example.com", signup_date=date(2023, 2, 2))
    user_row_3 = User(id=3, username="charlie", email="charlie@example.com", signup_date=date(2023, 3, 3))
    user_row_4 = User(id=4, username="diana", email="diana@example.com", signup_date=date(2023, 4, 4))
    category_row_1 = Category(id=1, name="Technology", description="Videos related to tech.")
    category_row_2 = Category(id=2, name="Education", description="Educational videos.")
    category_row_3 = Category(id=3, name="Lifestyle", description="Lifestyle content.")
    category_row_4 = Category(id=4, name="Programming", description="Programming tutorials.")
    tag_row_1 = Tag(id=1, name="AI")
    tag_row_2 = Tag(id=2, name="Python")
    tag_row_3 = Tag(id=3, name="Machine Learning")
    tag_row_4 = Tag(id=4, name="Tutorial")
    video_tag_row_1 = VideoTag(id=1, video_id=1, tag_id=1)
    video_tag_row_2 = VideoTag(id=2, video_id=2, tag_id=3)
    video_tag_row_3 = VideoTag(id=3, video_id=3, tag_id=2)
    video_tag_row_4 = VideoTag(id=4, video_id=4, tag_id=3)
    comment_row_1 = Comment(id=1, content="Great video!", timestamp=datetime(2023, 5, 1, 10, 0), user_id=2, video_id=1)
    comment_row_2 = Comment(id=2, content="Very insightful.", timestamp=datetime(2023, 5, 2, 11, 30), user_id=3, video_id=2)
    comment_row_3 = Comment(id=3, content="Loved it.", timestamp=datetime(2023, 5, 3, 12, 45), user_id=4, video_id=3)
    comment_row_4 = Comment(id=4, content="Informative.", timestamp=datetime(2023, 5, 4, 14, 0), user_id=1, video_id=4)
    playlist_row_1 = Playlist(id=1, name="Tech Videos", creation_date=date(2023, 6, 1), user_id=1)
    playlist_row_2 = Playlist(id=2, name="Learning Python", creation_date=date(2023, 6, 2), user_id=2)
    playlist_row_3 = Playlist(id=3, name="AI Concepts", creation_date=date(2023, 6, 3), user_id=3)
    playlist_row_4 = Playlist(id=4, name="ML Techniques", creation_date=date(2023, 6, 4), user_id=4)
    playlist_video_row_1 = PlaylistVideo(id=1, playlist_id=1, video_id=1)
    playlist_video_row_2 = PlaylistVideo(id=2, playlist_id=2, video_id=3)
    playlist_video_row_3 = PlaylistVideo(id=3, playlist_id=3, video_id=1)
    playlist_video_row_4 = PlaylistVideo(id=4, playlist_id=4, video_id=4)
    reaction_row_1 = Reaction(id=1, type="like", timestamp=datetime(2023, 7, 1, 15, 0), user_id=1, video_id=1)
    reaction_row_2 = Reaction(id=2, type="dislike", timestamp=datetime(2023, 7, 2, 16, 30), user_id=2, video_id=2)
    reaction_row_3 = Reaction(id=3, type="like", timestamp=datetime(2023, 7, 3, 17, 45), user_id=3, video_id=3)
    reaction_row_4 = Reaction(id=4, type="like", timestamp=datetime(2023, 7, 4, 18, 0), user_id=4, video_id=4)
    subscription_row_1 = Subscription(id=1, subscriber_id=1, subscribed_to_id=2, subscribe_date=date(2023, 8, 1))
    subscription_row_2 = Subscription(id=2, subscriber_id=2, subscribed_to_id=3, subscribe_date=date(2023, 8, 2))
    subscription_row_3 = Subscription(id=3, subscriber_id=3, subscribed_to_id=4, subscribe_date=date(2023, 8, 3))
    subscription_row_4 = Subscription(id=4, subscriber_id=4, subscribed_to_id=1, subscribe_date=date(2023, 8, 4))
    resolution_row_1 = Resolution(id=1, video_id=1, quality="1080p")
    resolution_row_2 = Resolution(id=2, video_id=2, quality="720p")
    resolution_row_3 = Resolution(id=3, video_id=3, quality="480p")
    resolution_row_4 = Resolution(id=4, video_id=4, quality="4K")
    history_row_1 = History(id=1, user_id=1, video_id=2, last_watched=datetime(2023, 9, 1, 12, 0))
    history_row_2 = History(id=2, user_id=2, video_id=3, last_watched=datetime(2023, 9, 2, 13, 30))
    history_row_3 = History(id=3, user_id=3, video_id=4, last_watched=datetime(2023, 9, 3, 14, 45))
    history_row_4 = History(id=4, user_id=4, video_id=1, last_watched=datetime(2023, 9, 4, 15, 0))
    
    
    
    session.add_all([video_row_1, video_row_2, video_row_3, video_row_4, user_row_1, user_row_2, user_row_3, user_row_4, category_row_1, category_row_2, category_row_3, category_row_4, tag_row_1, tag_row_2, tag_row_3, tag_row_4, video_tag_row_1, video_tag_row_2, video_tag_row_3, video_tag_row_4, comment_row_1, comment_row_2, comment_row_3, comment_row_4, playlist_row_1, playlist_row_2, playlist_row_3, playlist_row_4, playlist_video_row_1, playlist_video_row_2, playlist_video_row_3, playlist_video_row_4, reaction_row_1, reaction_row_2, reaction_row_3, reaction_row_4, subscription_row_1, subscription_row_2, subscription_row_3, subscription_row_4, resolution_row_1, resolution_row_2, resolution_row_3, resolution_row_4, history_row_1, history_row_2, history_row_3, history_row_4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
