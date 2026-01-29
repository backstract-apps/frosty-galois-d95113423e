from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Enrollments(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str]=None


class ReadEnrollments(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: str
    course_code: str
    credits: int


class ReadCourses(BaseModel):
    course_name: str
    course_code: str
    credits: int
    class Config:
        from_attributes = True


class Students(BaseModel):
    first_name: str
    last_name: str
    email: str
    date_of_birth: Optional[datetime.date]=None
    enrollment_date: Optional[datetime.date]=None


class ReadStudents(BaseModel):
    first_name: str
    last_name: str
    email: str
    date_of_birth: Optional[datetime.date]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostCourses(BaseModel):
    course_name: str = Field(..., max_length=100)
    course_code: str = Field(..., max_length=20)
    credits: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Union[int, float] = Field(...)
    course_id: Union[int, float] = Field(...)
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: str = Field(..., max_length=100)
    date_of_birth: Optional[Any]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Union[int, float] = Field(...)
    course_name: str = Field(..., max_length=100)
    course_code: str = Field(..., max_length=20)
    credits: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Union[int, float] = Field(...)
    student_id: Union[int, float] = Field(...)
    course_id: Union[int, float] = Field(...)
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: str = Field(..., max_length=100)
    date_of_birth: Optional[Any]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetEnrollmentsEnrollmentIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_enrollment_id"""
    enrollment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for get_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCoursesCourseIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_course_id"""
    course_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteEnrollmentsEnrollmentIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_enrollment_id"""
    enrollment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetCoursesCourseIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_course_id"""
    course_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
