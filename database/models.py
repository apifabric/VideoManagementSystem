# coding: utf-8
from sqlalchemy import DECIMAL, DateTime  # API Logic Server GenAI assist
from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

########################################################################################################################
# Classes describing database for SqlAlchemy ORM, initially created by schema introspection.
#
# Alter this file per your database maintenance policy
#    See https://apilogicserver.github.io/Docs/Project-Rebuild/#rebuilding
#
# Created:  September 10, 2025 17:51:03
# Database: sqlite:////tmp/tmp.EP1bT7jijQ-01K4TBTYSE525E4VJS1BF2J4HC/VideoManagementSystem/database/db.sqlite
# Dialect:  sqlite
#
# mypy: ignore-errors
########################################################################################################################
 
from database.system.SAFRSBaseX import SAFRSBaseX, TestBase
from flask_login import UserMixin
import safrs, flask_sqlalchemy, os
from safrs import jsonapi_attr
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.sql.sqltypes import NullType
from typing import List

db = SQLAlchemy() 
Base = declarative_base()  # type: flask_sqlalchemy.model.DefaultMeta
metadata = Base.metadata

#NullType = db.String  # datatype fixup
#TIMESTAMP= db.TIMESTAMP

from sqlalchemy.dialects.sqlite import *

if os.getenv('APILOGICPROJECT_NO_FLASK') is None or os.getenv('APILOGICPROJECT_NO_FLASK') == 'None':
    Base = SAFRSBaseX   # enables rules to be used outside of Flask, e.g., test data loading
else:
    Base = TestBase     # ensure proper types, so rules work for data loading
    print('*** Models.py Using TestBase ***')



class Category(Base):  # type: ignore
    """
    description: A class representing a category, including name and description.
    """
    __tablename__ = 'category'
    _s_collection_name = 'Category'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    VideoList : Mapped[List["Video"]] = relationship(back_populates="category")



class Tag(Base):  # type: ignore
    """
    description: A class representing tags that can be associated with videos.
    """
    __tablename__ = 'tag'
    _s_collection_name = 'Tag'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    VideoTagList : Mapped[List["VideoTag"]] = relationship(back_populates="tag")



class User(Base):  # type: ignore
    """
    description: A class representing user details, including username, email, and signup date.
    """
    __tablename__ = 'user'
    _s_collection_name = 'User'  # type: ignore

    id = Column(Integer, primary_key=True)
    username = Column(String)
    email = Column(String)
    signup_date = Column(Date)

    # parent relationships (access parent)

    # child relationships (access children)
    PlaylistList : Mapped[List["Playlist"]] = relationship(back_populates="user")
    SubscriptionList : Mapped[List["Subscription"]] = relationship(foreign_keys='[Subscription.subscribed_to_id]', back_populates="subscribed_to")
    subscriberSubscriptionList : Mapped[List["Subscription"]] = relationship(foreign_keys='[Subscription.subscriber_id]', back_populates="subscriber")
    VideoList : Mapped[List["Video"]] = relationship(back_populates="user")
    CommentList : Mapped[List["Comment"]] = relationship(back_populates="user")
    HistoryList : Mapped[List["History"]] = relationship(back_populates="user")
    ReactionList : Mapped[List["Reaction"]] = relationship(back_populates="user")



class Playlist(Base):  # type: ignore
    """
    description: A class representing user-created playlists.
    """
    __tablename__ = 'playlist'
    _s_collection_name = 'Playlist'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)
    creation_date = Column(Date)
    user_id = Column(ForeignKey('user.id'))

    # parent relationships (access parent)
    user : Mapped["User"] = relationship(back_populates=("PlaylistList"))

    # child relationships (access children)
    PlaylistVideoList : Mapped[List["PlaylistVideo"]] = relationship(back_populates="playlist")



class Subscription(Base):  # type: ignore
    """
    description: A class representing the relationship wherein users subscribe to other users.
    """
    __tablename__ = 'subscription'
    _s_collection_name = 'Subscription'  # type: ignore

    id = Column(Integer, primary_key=True)
    subscriber_id = Column(ForeignKey('user.id'))
    subscribed_to_id = Column(ForeignKey('user.id'))
    subscribe_date = Column(Date)

    # parent relationships (access parent)
    subscribed_to : Mapped["User"] = relationship(foreign_keys='[Subscription.subscribed_to_id]', back_populates=("SubscriptionList"))
    subscriber : Mapped["User"] = relationship(foreign_keys='[Subscription.subscriber_id]', back_populates=("subscriberSubscriptionList"))

    # child relationships (access children)



class Video(Base):  # type: ignore
    """
    description: A class representing video details including title, duration, creation date, user, and category.
    """
    __tablename__ = 'video'
    _s_collection_name = 'Video'  # type: ignore

    id = Column(Integer, primary_key=True)
    title = Column(String)
    duration = Column(Integer)
    creation_date = Column(Date)
    user_id = Column(ForeignKey('user.id'))
    category_id = Column(ForeignKey('category.id'))

    # parent relationships (access parent)
    category : Mapped["Category"] = relationship(back_populates=("VideoList"))
    user : Mapped["User"] = relationship(back_populates=("VideoList"))

    # child relationships (access children)
    CommentList : Mapped[List["Comment"]] = relationship(back_populates="video")
    HistoryList : Mapped[List["History"]] = relationship(back_populates="video")
    PlaylistVideoList : Mapped[List["PlaylistVideo"]] = relationship(back_populates="video")
    ReactionList : Mapped[List["Reaction"]] = relationship(back_populates="video")
    ResolutionList : Mapped[List["Resolution"]] = relationship(back_populates="video")
    VideoTagList : Mapped[List["VideoTag"]] = relationship(back_populates="video")



class Comment(Base):  # type: ignore
    """
    description: A class representing user comments on videos.
    """
    __tablename__ = 'comment'
    _s_collection_name = 'Comment'  # type: ignore

    id = Column(Integer, primary_key=True)
    content = Column(String)
    timestamp = Column(DateTime)
    user_id = Column(ForeignKey('user.id'))
    video_id = Column(ForeignKey('video.id'))

    # parent relationships (access parent)
    user : Mapped["User"] = relationship(back_populates=("CommentList"))
    video : Mapped["Video"] = relationship(back_populates=("CommentList"))

    # child relationships (access children)



class History(Base):  # type: ignore
    """
    description: A class representing the watch history of users.
    """
    __tablename__ = 'history'
    _s_collection_name = 'History'  # type: ignore

    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey('user.id'))
    video_id = Column(ForeignKey('video.id'))
    last_watched = Column(DateTime)

    # parent relationships (access parent)
    user : Mapped["User"] = relationship(back_populates=("HistoryList"))
    video : Mapped["Video"] = relationship(back_populates=("HistoryList"))

    # child relationships (access children)



class PlaylistVideo(Base):  # type: ignore
    """
    description: A class representing the association of videos within playlists.
    """
    __tablename__ = 'playlist_video'
    _s_collection_name = 'PlaylistVideo'  # type: ignore

    id = Column(Integer, primary_key=True)
    playlist_id = Column(ForeignKey('playlist.id'))
    video_id = Column(ForeignKey('video.id'))

    # parent relationships (access parent)
    playlist : Mapped["Playlist"] = relationship(back_populates=("PlaylistVideoList"))
    video : Mapped["Video"] = relationship(back_populates=("PlaylistVideoList"))

    # child relationships (access children)



class Reaction(Base):  # type: ignore
    """
    description: A class representing user reactions to videos (like, dislike).
    """
    __tablename__ = 'reaction'
    _s_collection_name = 'Reaction'  # type: ignore

    id = Column(Integer, primary_key=True)
    type = Column(String)
    timestamp = Column(DateTime)
    user_id = Column(ForeignKey('user.id'))
    video_id = Column(ForeignKey('video.id'))

    # parent relationships (access parent)
    user : Mapped["User"] = relationship(back_populates=("ReactionList"))
    video : Mapped["Video"] = relationship(back_populates=("ReactionList"))

    # child relationships (access children)



class Resolution(Base):  # type: ignore
    """
    description: A class representing available resolutions for a video.
    """
    __tablename__ = 'resolution'
    _s_collection_name = 'Resolution'  # type: ignore

    id = Column(Integer, primary_key=True)
    video_id = Column(ForeignKey('video.id'))
    quality = Column(String)

    # parent relationships (access parent)
    video : Mapped["Video"] = relationship(back_populates=("ResolutionList"))

    # child relationships (access children)



class VideoTag(Base):  # type: ignore
    """
    description: A class representing the association between videos and tags.
    """
    __tablename__ = 'video_tag'
    _s_collection_name = 'VideoTag'  # type: ignore

    id = Column(Integer, primary_key=True)
    video_id = Column(ForeignKey('video.id'))
    tag_id = Column(ForeignKey('tag.id'))

    # parent relationships (access parent)
    tag : Mapped["Tag"] = relationship(back_populates=("VideoTagList"))
    video : Mapped["Video"] = relationship(back_populates=("VideoTagList"))

    # child relationships (access children)
